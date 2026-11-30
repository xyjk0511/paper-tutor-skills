#!/usr/bin/env python3
"""Build self-contained WorkBuddy ZIPs; does not upload or submit for review.

Uses only tracked skills resources and Python's standard library. Each ZIP has
one discoverable SKILL.md and a private copy of the suite preserving imports.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote, unquote, urlsplit
import zipfile

from validate_commands import registry_names, validate

ROOT = Path(__file__).resolve().parents[1]
METADATA = Path(__file__).with_name("workbuddy_metadata.json")
REQUIRED = ("name", "display_name", "display_name_en", "description",
            "description_zh", "description_en", "version", "author")


def split_skill(text: str) -> tuple[dict[str, str], str]:
    """Read the repository's flat scalar frontmatter, not arbitrary YAML."""
    if not text.startswith("---\n"):
        raise ValueError("Missing skill frontmatter")
    header, body = text[4:].split("\n---\n", 1)
    fields = {}
    for line in header.splitlines():
        key, value = line.split(": ", 1)
        fields[key] = value
    return fields, body.lstrip()


def tracked_resources(root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", "skills/"], cwd=root,
        check=True, capture_output=True,
    )
    paths = [Path(p.decode("utf-8")) for p in result.stdout.split(b"\0") if p]
    for path in paths:
        source = root / path
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Missing or symbolic-link resource: {path}")
        if any(part.startswith(".") or part == "__pycache__" for part in path.parts):
            raise ValueError(f"Unexpected hidden/cache resource: {path}")
    return sorted(paths)


def adapt_links(text: str, source: Path, root: Path, revision: str,
                rename_entries: bool = True) -> str:
    """Keep runtime links local; point repository-only docs at the source commit."""
    def replace(match):
        target = match[1]
        parsed = urlsplit(target)
        if parsed.scheme or target.startswith(("#", "//")):
            return match[0]
        resolved = (source.parent / unquote(parsed.path)).resolve()
        if not resolved.is_file():
            # Workflow examples link to user-project outputs created at runtime.
            if target.startswith(("./references/", "references/", "./scripts/", "scripts/")) or re.match(r"(?:\.\./)+(?:paper-|_shared/)", target):
                raise ValueError(f"Broken source link: {source.relative_to(root)} -> {target}")
            return match[0]
        if resolved.is_relative_to(root / "skills"):
            if rename_entries and resolved.name == "SKILL.md":
                return "](" + target.replace("SKILL.md", "ENTRY.md") + ")"
            return match[0]
        relative = resolved.relative_to(root).as_posix()
        url = f"https://github.com/cabbage2000-lab/paper-tutor-skills/blob/{revision}/{quote(relative)}"
        if parsed.fragment:
            url += "#" + parsed.fragment
        return "](" + url + ")"
    return re.sub(r"\]\(([^)]+)\)", replace, text)


def make_payload(root: Path, resources: list[Path], revision: str) -> dict[str, bytes]:
    payload = {}
    for relative in resources:
        source = root / relative
        destination = Path("references/suite") / relative
        if source.suffix == ".md":
            text = source.read_text(encoding="utf-8")
            if source.name == "SKILL.md":
                _, text = split_skill(text)
                destination = destination.with_name("ENTRY.md")
            if relative.as_posix() == "skills/_shared/references/入口路由约定.md":
                text = text.replace("读取该入口的 `SKILL.md`", "读取本包内该入口的 `ENTRY.md`")
            payload[destination.as_posix()] = adapt_links(text, source, root, revision).encode("utf-8")
        else:
            payload[destination.as_posix()] = source.read_bytes()
    payload["LICENSE"] = (root / "LICENSE").read_bytes()
    return payload


def skill_metadata(original: dict, name: str, catalog: dict, version: str, author: str) -> dict:
    if original["name"] != name or original["version"] != version:
        raise ValueError(f"Skill identity/version mismatch: {name}")
    metadata = {"name": name, "display_name": original["displayName"],
                "description": original["description"], **catalog[name],
                "version": version, "author": author}
    for key in REQUIRED:
        if not isinstance(metadata.get(key), str) or not metadata[key].strip():
            raise ValueError(f"Missing required WorkBuddy field: {name}.{key}")
    return metadata


def render_skill(metadata: dict) -> bytes:
    # JSON strings and arrays are valid YAML and safely quote colons/newlines.
    header = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                       for key, value in metadata.items())
    name = metadata["name"]
    body = f"""# {metadata['display_name']}

这是 Paper-Tutor-Skills 的 WorkBuddy 独立分发包。先读取
@references/suite/skills/{name}/ENTRY.md
（[当前入口](references/suite/skills/{name}/ENTRY.md)），按用户意图只加载相关流程及其必要参考资料。

## 包内路径

本包已携带完整内部流程与共享资源，无需再安装其他入口来补齐依赖。
`references/suite/skills/` 对应源码中的 `skills/`；流程相对路径以流程文件所在目录解析。
文档中 `skills/...`、`_shared/...` 的路径均相对这个包内副本解析。
其他入口只作为 `ENTRY.md` 参考文档保留，按明确任务需要读取，不注册额外技能。
执行脚本前解析其绝对路径，工作目录始终是用户研究项目，产物不得写入技能安装目录。
沿用原流程的用户确认点、学术诚信边界和开发中状态，不自动执行完整研究链路。

## 使用条件与数据

需要宿主具备本地文件读写能力；确定性脚本需要 Python 3.9+（标准库）。
在线检索与引用核验会向选用的文献服务发送检索词、DOI 或待匹配题录；执行前说明服务与用途，
按用户授权使用，不发送无关稿件内容。网络或配额失败时明确标注未核验或待人工核对。
数据源包括 Crossref、OpenAlex、Semantic Scholar、arXiv、PubMed、ERIC 与 DOI 注册服务，
实际选择遵循对应流程；可选 API 凭证由用户在本地配置，不随包提供。
中文数据库部分任务需用户在有权访问的数据库操作并回填，相关账号或订阅由用户自行准备。
文档转换按格式需要 pandoc，PDF 另需 XeLaTeX 与中文字体；缺失时说明限制并征求安装意愿。
研究产物、缓存和 `.paper/` 留痕保留在本地，处理范围与清理由用户决定；
不自动上传研究项目，也不添加遥测服务。宿主自身的数据处理遵循其规则。

套件按 [PolyForm Noncommercial 1.0.0](LICENSE) 提供，限非商业使用。
内置 CSL 样式另按其[许可与来源](references/suite/skills/paper-typeset/references/csl/LICENSE)分发。
问题可通过 https://github.com/cabbage2000-lab/paper-tutor-skills/issues 反馈。
"""
    return f"---\n{header}\n---\n\n{body}".encode("utf-8")


def build(output: Path, root: Path = ROOT) -> dict:
    root = root.resolve()
    errors = validate(root / "skills")
    if errors:
        raise ValueError("\n".join(errors))
    public = registry_names(root / "skills/_shared/commands.yaml")
    catalog = json.loads(METADATA.read_text(encoding="utf-8"))
    if public != set(catalog):
        raise ValueError("WorkBuddy metadata must match the public entry registry")
    plugin = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    version = plugin["version"]
    if (root / "skills/_shared/VERSION").read_text().strip() != version:
        raise ValueError("Suite version mismatch")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    payload = make_payload(root, tracked_resources(root), revision)
    manifest = {"version": version, "source_commit": revision,
                "upload_status": "not_uploaded", "packages": []}
    entries = {}
    for name in sorted(public):
        original, _ = split_skill((root / "skills" / name / "SKILL.md").read_text(encoding="utf-8"))
        entries[name] = skill_metadata(original, name, catalog, version, plugin["author"]["name"])
    output.mkdir(parents=True, exist_ok=True)
    for name, metadata in entries.items():
        files = {**payload, "SKILL.md": render_skill(metadata)}
        archive = output / f"{name}-{version}.zip"
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for path, data in sorted(files.items()):
                info = zipfile.ZipInfo(f"{name}/{path}", date_time=(2020, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                zf.writestr(info, data)
        manifest["packages"].append({"name": name, "file": archive.name,
            "bytes": archive.stat().st_size, "files": len(files),
            "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(), "metadata": metadata})
    (output / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/workbuddy")
    args = parser.parse_args()
    manifest = build(args.output)
    for package in manifest["packages"]:
        print(f"{package['file']}: {package['bytes']} bytes, {package['files']} files")
    print(f"Prepared {len(manifest['packages'])} packages; not uploaded. Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
