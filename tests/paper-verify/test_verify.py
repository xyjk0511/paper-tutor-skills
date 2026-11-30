"""paper-verify scripts/verify.py 编排测试——mock fetch_batch，验证解析→判定→报告→落盘拼装。

不联网：fetch 注入构造好的 BatchResult。judge / report / parse 的细节已各有单测，
本测试只验编排（输入到产物）是否正确串联。
"""
from __future__ import annotations

import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime
from unittest.mock import patch

_REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_REPO / "skills" / "_shared"))
sys.path.insert(0, str(_REPO / "skills" / "paper-verify" / "scripts"))

import verify  # noqa: E402
from paper_shared.datasources.models import BatchResult, Evidence, Ref  # noqa: E402
from paper_shared.datasources.batch import BatchEngine  # noqa: E402


def _fake_fetch(evidences, network_status="ok"):
    batch = BatchResult(evidences=evidences, stats={}, network_status=network_status)
    return lambda *a, **k: batch


class TestVerifyEndToEnd(unittest.TestCase):
    def test_not_found_and_pending_mocked_fetch(self):
        bib = ('@article{a, title={A Fake}, doi={10.9999/fake.0001}}\n'
               '@article{b, title={中文研究}, doi={10.3969/x}}')
        evidences = {
            "r1": Evidence(ref_id="r1", input=Ref(id="r1", doi="10.9999/fake.0001"),
                           doi_ra="not_registered"),
            "r2": Evidence(ref_id="r2", input=Ref(id="r2", doi="10.3969/x"),
                           doi_ra="ISTIC"),
        }
        with tempfile.TemporaryDirectory() as d:
            args = verify._parse_args(["--text", bib, "--out-dir", d, "--no-format"])
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = verify.run(args, fetch=_fake_fetch(evidences))
            self.assertEqual(rc, 0)

            jsons = sorted(pathlib.Path(d).glob("verify-*.json"))
            mds = sorted(pathlib.Path(d).glob("verify-*.md"))
            self.assertEqual(len(jsons), 1)
            self.assertEqual(len(mds), 1)

            data = json.loads(jsons[0].read_text(encoding="utf-8"))
            self.assertEqual(data["stats"]["total"], 2)
            self.assertEqual(data["stats"]["by_status"].get("NOT_FOUND"), 1)
            self.assertEqual(data["stats"]["by_status"].get("PENDING_MANUAL"), 1)

            md = mds[0].read_text(encoding="utf-8")
            self.assertIn("疑似不存在", md)
            self.assertIn("人工核对包", md)          # PENDING_MANUAL 条目内嵌核对包

            summary = json.loads(buf.getvalue())
            self.assertEqual(summary["total"], 2)
            self.assertEqual(summary["report_json"], str(jsons[0]))

    def test_manual_result_upgrades_to_verified(self):
        first = '@article{a, title={中文研究甲}, doi={10.3969/x}}'
        second = '@article{b, title={中文研究乙}, doi={10.3969/y}}'
        with tempfile.TemporaryDirectory() as d:
            fetch = _fake_fetch({})
            manual_path = self._report(d, fetch, "--text", first + "\n" + second)["report_json"]
            path = pathlib.Path(manual_path)
            original = json.loads(path.read_text())
            original["items"][0]["manual_result"] = {"verified": True, "checked_at": "2026-07-26"}
            path.write_text(json.dumps(original), encoding="utf-8")
            for text, statuses in [
                (first + "\n" + second, ["VERIFIED", "PENDING_MANUAL"]),
                (second + "\n" + first, ["PENDING_MANUAL", "VERIFIED"]),
                (second, ["PENDING_MANUAL"]),
                (first.replace("10.3969/x", "10.3969/z"), ["PENDING_MANUAL"]),
                (first + "\n" + first, ["PENDING_MANUAL", "PENDING_MANUAL"]),
            ]:
                with self.subTest(text=text), redirect_stderr(io.StringIO()) as stderr:
                    summary = self._report(d, fetch, "--text", text, "--apply-manual", manual_path)
                    data = json.loads(pathlib.Path(summary["report_json"]).read_text())
                    self.assertEqual([item["status"] for item in data["items"]], statuses)
                    if "VERIFIED" not in statuses:
                        self.assertIn("无法唯一匹配", stderr.getvalue())
            original["items"][0]["manual_result"]["verified"] = "false"
            path.write_text(json.dumps(original), encoding="utf-8")
            summary = self._report(d, fetch, "--text", first, "--apply-manual", manual_path)
            self.assertEqual(summary["by_status"], {"PENDING_MANUAL": 1})

    def _report(self, directory, fetch, *options):
        args = verify._parse_args(["--out-dir", directory, *options])
        with redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(verify.run(args, fetch=fetch), 0)
        return json.loads(stdout.getvalue())

    def test_same_minute_keeps_independent_reports(self):
        with tempfile.TemporaryDirectory() as d, patch.object(verify, "datetime") as clock:
            clock.now.return_value = datetime(2026, 11, 30, 10, 10)
            first = self._report(d, _fake_fetch({}), "--doi", "10.3969/x")
            report_keys = ("report_json", "report_md", "report_html")
            original = {key: pathlib.Path(first[key]).read_bytes() for key in report_keys}
            second = self._report(d, _fake_fetch({}), "--doi", "10.3969/y")
            for key in report_keys:
                self.assertNotEqual(first[key], second[key])
                self.assertEqual(pathlib.Path(first[key]).read_bytes(), original[key])
                self.assertTrue(pathlib.Path(second[key]).is_file())

    def test_checkpoints_are_stable_per_input_and_mode(self):
        with tempfile.TemporaryDirectory() as d:
            calls = []

            def interrupted(refs, *, state_path, **kwargs):
                calls.append(state_path)
                state_path.write_text("interrupted")
                raise InterruptedError

            with patch.object(verify, "datetime") as clock:
                clock.now.return_value = datetime(2026, 11, 30, 10, 10)
                with self.assertRaises(InterruptedError):
                    self._report(d, interrupted, "--doi", "10.3969/x")

                def complete(refs, *, state_path, **kwargs):
                    calls.append(state_path)
                    return _fake_fetch({})()

                clock.now.return_value = datetime(2026, 11, 30, 10, 11)
                self._report(d, complete, "--doi", "10.3969/y")
                self._report(d, complete, "--doi", "10.3969/x", "--no-cache")
                self.assertTrue(calls[0].is_file())
                self._report(d, complete, "--doi", "10.3969/x")
            self.assertEqual(len(set(calls)), 3)
            self.assertEqual(calls[0], calls[-1])
            self.assertFalse(calls[0].exists())

    def test_adopts_legacy_checkpoint_only_for_same_citation(self):
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            ref = Ref(**verify.parse_refs.parse_single("10.3969/x").to_ref_dict())
            evidence = Evidence(ref_id=ref.id, input=ref)
            old = out / "verify-20261130-1010.progress.json"
            engine = BatchEngine(verify.Registry.load(), state_path=old)
            engine._save_state([ref], {ref.id: evidence}, {ref.id})
            with verify._checkpoint(out, [ref], fresh=True) as fresh:
                self.assertFalse(fresh.exists())
            with verify._checkpoint(out, [ref], fresh=False) as migrated:
                self.assertTrue(migrated.exists())
                self.assertFalse(old.exists())
                with self.assertRaises(BlockingIOError):
                    with verify._checkpoint(out, [ref], fresh=False):
                        self.fail("Two processes must not own the same checkpoint")

    def test_no_input_returns_error(self):
        args = verify._parse_args([])
        with redirect_stderr(io.StringIO()):
            rc = verify.run(args, fetch=lambda *a, **k: None)
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main()
