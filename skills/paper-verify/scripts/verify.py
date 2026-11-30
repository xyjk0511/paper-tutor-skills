#!/usr/bin/env python3
"""paper-verify 引用核验主入口（spec §3 数据流）。

编排：解析输入（文本 / .bib / 单条 DOI|标题）→ fetch_batch 取证（复用 _shared，
带断点续验）→ judge 六态判定 → format_check 格式检查（默认开）→ report 组装
JSON + Markdown、report_html 渲染 HTML 视图（默认开）→ 落盘 → stdout 输出摘要 JSON。
三份产物同源于一份 payload：HTML 给人读（六态筛选 + 证据链折叠 + 可点 DOI）、
Markdown 给纯文本环境与 diff、JSON 给机器（断点续验、manual_result 回填）。

与 paper-search「脚本只吐 stdout」惯例不同：verify 的产物是「报告 artifact」
（含断点续验 progress.json，必须脚本管理），故脚本带 --out-dir 直接落盘——定位同
paper-search 的 render_html.py：把已判定的证据渲染成最终报告，不产生研究内容。
stdout 吐摘要（六态分布 + 三份报告路径），供宿主向用户呈现。

run() 接受 fetch 注入（测试用，默认门面 fetch_batch），便于离线确定性测编排。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import sys
import time
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import datetime, timezone
from uuid import uuid4

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "_shared"))
from paper_shared.datasources import fetch_batch  # noqa: E402
from paper_shared.datasources.batch import state_fingerprint  # noqa: E402
from paper_shared.datasources.models import Evidence, Ref, normalize_doi  # noqa: E402
from paper_shared.datasources.registry import Registry  # noqa: E402

import format_check  # noqa: E402
import judge  # noqa: E402
import parse_refs  # noqa: E402
import report  # noqa: E402
import report_html  # noqa: E402


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _fingerprint(refs) -> str:
    h = hashlib.sha256()
    for r in refs:
        h.update((r.raw_text or r.title or "").encode("utf-8"))
        h.update(b"\x00")
    return "sha256:" + h.hexdigest()[:16]


def _load_input(args) -> list:
    if args.doi:
        return [parse_refs.parse_single(args.doi)]
    if args.title:
        return [parse_refs.parse_single(args.title)]
    if args.input:
        text = pathlib.Path(args.input).read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    else:
        return []
    return parse_refs.parse_text(text)


def _reference_identity(parsed):
    if parsed.get("parse_status") != "ok" or not (parsed.get("doi") or parsed.get("title")):
        return None
    # Ignore the row ID and display numbering, while checking the citation's parsed content.
    return (normalize_doi(parsed.get("doi") or ""), parsed.get("title"),
            tuple(parsed.get("authors") or []), parsed.get("year"),
            parsed.get("venue"), parsed.get("type"))


def _load_manual(path: str, refs: list) -> dict:
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    current = [(ref.id, _reference_identity(ref.to_dict())) for ref in refs]
    current_counts = Counter(identity for _, identity in current)
    previous = defaultdict(list)
    pending = 0
    for item in data.get("items", []):
        identity = _reference_identity(item.get("parsed") or {})
        result = item.get("manual_result")
        previous[identity].append(result)
        pending += bool(result)
    matched = {}
    for rid, identity in current:
        if identity and current_counts[identity] == 1 and len(previous.get(identity, ())) == 1:
            result = previous[identity][0]
            if isinstance(result, dict) and result:
                matched[rid] = result
    if pending > len(matched):
        sys.stderr.write(f"有 {pending - len(matched)} 条人工回填无法唯一匹配当前引用，请重新核对。\n")
    return matched


def _adopt_old_checkpoint(out_dir, state_path, refs):
    """Recover minute-named checkpoints written by earlier versions."""
    if state_path.exists():
        return
    fingerprint = state_fingerprint(refs)
    inputs = {ref.id: ref.to_dict() for ref in refs}
    for path in sorted(out_dir.glob("verify-????????-????.progress.json"), reverse=True):
        try:
            state = json.loads(path.read_text(encoding="utf-8"))
            if state.get("fingerprint") != fingerprint:
                continue
            done = state["done"]
            evidences = state["evidences"]
            if (not done or set(evidences) != set(done)
                    or any(evidences[rid]["input"] != inputs[rid] for rid in done)):
                continue
        except (OSError, UnicodeError, ValueError, TypeError, KeyError, AttributeError):
            continue
        path.replace(state_path)
        break


@contextmanager
def _checkpoint(out_dir, refs, *, fresh):
    key = hashlib.sha256(json.dumps([fresh, [ref.to_dict() for ref in refs]],
                                   sort_keys=True).encode()).hexdigest()
    directory = out_dir / ".verify-progress"
    directory.mkdir(parents=True, exist_ok=True)
    state_path = directory / f"{key}.json"
    # The OS releases the lock even after an abrupt interruption. Keep its path stable.
    with (directory / f"{key}.lock").open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise BlockingIOError("无法锁定核验进度。若相同输入正在核验，请等待该任务结束后重试。") from exc
        if not fresh:
            _adopt_old_checkpoint(out_dir, state_path, refs)
        yield state_path


def _resolve_out_dir(out_dir) -> pathlib.Path:
    if out_dir:
        return pathlib.Path(out_dir)
    if pathlib.Path(".paper").exists():
        return pathlib.Path(".paper/review")
    return pathlib.Path(".")


def _sources_checked() -> list:
    """从注册表组装报告「已查源清单」（数据源 spec §7：清单是产品输出的一部分）。"""
    reg = Registry.load()
    out = []
    for s in reg.api_sources():
        if s.role == "core":
            out.append({"source": s.id, "name_zh": s.name_zh, "role": s.role, "coverage": "自动核验"})
    for s in reg.guided_sources():
        out.append({"source": s.id, "name_zh": s.name_zh, "role": "guided", "coverage": "待人工核对"})
    return out


def _parse_args(argv):
    p = argparse.ArgumentParser(
        description="paper-verify 引用核验：真实 API 取证 + 六态判定 + HTML/Markdown/JSON 报告。")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--input", help="参考文献文件路径（.bib / .md / .txt）")
    g.add_argument("--text", help="直接粘贴的参考文献文本")
    g.add_argument("--doi", help="单条 DOI 核验")
    g.add_argument("--title", help="单条标题核验")
    p.add_argument("--out-dir", help="报告输出目录（默认 .paper/review/，无则当前目录）")
    p.add_argument("--apply-manual", help="读旧报告 JSON 的 manual_result 回填（重跑升级 PENDING）")
    p.add_argument("--no-format", action="store_true", help="跳过 GB/T 7714 格式检查")
    p.add_argument("--no-cache", action="store_true", help="强制刷新缓存（投稿前终检）")
    p.add_argument("--no-html", action="store_true",
                   help="跳过 HTML 视图（默认生成，是给人读的主产物）")
    return p.parse_args(argv)


def run(args, fetch=None) -> int:
    """编排主流程。fetch 可注入（测试用），默认门面 fetch_batch。返回退出码。"""
    refs = _load_input(args)
    if not refs:
        sys.stderr.write("未解析出任何引用——请检查输入，或改用 --doi / --title 单条核验\n")
        return 2
    fetcher = fetch or fetch_batch
    manual_map = _load_manual(args.apply_manual, refs) if args.apply_manual else {}
    out_dir = _resolve_out_dir(args.out_dir)
    shared_refs = [Ref(**r.to_ref_dict()) for r in refs]

    def progress(msg):
        sys.stderr.write(msg + "\n")

    t0 = time.time()
    try:
        with _checkpoint(out_dir, shared_refs, fresh=args.no_cache) as state_path:
            batch = fetcher(shared_refs, state_path=state_path, progress=progress, fresh=args.no_cache)
            summary = _write_report(out_dir, refs, batch, manual_map, args, time.time() - t0)
            state_path.unlink(missing_ok=True)
    except BlockingIOError as exc:
        sys.stderr.write(f"{exc}\n")
        return 2
    json.dump(summary, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


def _write_report(out_dir, refs, batch, manual_map, args, elapsed):
    ts = datetime.now().strftime("%Y%m%d-%H%M")
    run_id = f"verify-{ts}-{uuid4().hex}"
    json_path = out_dir / f"{run_id}.json"
    md_path = out_dir / f"{run_id}.md"
    html_path = out_dir / f"{run_id}.html"

    items = []
    by_status = {}
    for r in refs:
        ev = batch.evidences.get(r.id) or Evidence(ref_id=r.id, input=Ref(id=r.id))
        rec = judge.judge(r, ev, manual_result=manual_map.get(r.id))
        fi = [] if args.no_format else format_check.check_format(r.id, r.raw_text or "", parsed=r)
        items.append({
            "ref_id": r.id, "raw_text": r.raw_text, "parsed": r.to_dict(),
            "status": rec.status,
            "field_notes": [n.to_dict() for n in rec.field_notes],
            "evidence_summary": rec.evidence_summary,
            "exit_guidance": rec.exit_guidance,
            "evidence": ev.to_dict(),
            "format_issues": [i.to_dict() for i in fi],
            "manual_result": manual_map.get(r.id),
        })
        by_status[rec.status] = by_status.get(rec.status, 0) + 1

    sources_queried = sorted({q.get("source") for it in items
                              for q in (it["evidence"].get("queries") or []) if q.get("source")})
    stats = {"total": len(refs), "by_status": by_status,
             "elapsed_s": round(elapsed, 1), "sources_queried": sources_queried}
    payload = report.build_json_payload(
        {"run_id": run_id, "created_at": _now_iso(), "fingerprint": _fingerprint(refs),
         "network_status": batch.network_status, "sources_checked": _sources_checked()},
        items, stats)

    report.write_outputs(payload, json_path, md_path)
    if not args.no_html:
        report_html.write_html(payload, html_path)

    summary = {"run_id": run_id, "network_status": batch.network_status,
               "total": len(refs), "by_status": by_status,
               "report_md": str(md_path), "report_json": str(json_path)}
    if not args.no_html:
        summary["report_html"] = str(html_path)   # 人读主产物，宿主优先指向它
    return summary


def main(argv=None) -> int:
    return run(_parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
