"""Exercise the expert ZIP contract and scripts after independent extraction."""
import copy
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import zipfile

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
try:
    import package_workbuddy as standalone
    import package_workbuddy_expert as packager
finally:
    sys.path.pop(0)


@pytest.fixture(scope="module")
def expert(tmp_path_factory):
    directory = tmp_path_factory.mktemp("expert-package")
    manifest = packager.build(directory / "output")
    archive = directory / "output" / manifest["file"]
    with zipfile.ZipFile(archive) as zf:
        assert zf.testzip() is None
        names = zf.namelist()
        assert len(names) == len(set(names)) == manifest["files"]
        assert all(p.startswith("paper-tutor/") and ".." not in Path(p).parts for p in names)
        files = {p.split("/", 1)[1]: zf.read(p) for p in names}
        zf.extractall(directory / "installed")
    return directory, manifest, files


@pytest.mark.parametrize("blank", [None, " "])
def test_both_builders_reject_incomplete_skill_metadata(tmp_path, monkeypatch, blank):
    catalog = json.loads(packager.METADATA.read_text(encoding="utf-8"))
    if blank is None:
        del catalog["paper-check"]["description_en"]
    else:
        catalog["paper-check"]["description_en"] = blank
    path = tmp_path / "catalog.json"
    path.write_text(json.dumps(catalog), encoding="utf-8")
    for builder in (standalone, packager):
        monkeypatch.setattr(builder, "METADATA", path)
        output = tmp_path / builder.__name__
        with pytest.raises(ValueError, match=r"paper-check\.description_en"):
            builder.build(output)
        assert not output.exists()


def test_expert_contract_and_resource_integrity(expert):
    directory, manifest, files = expert
    plugin = json.loads(files[".codebuddy-plugin/plugin.json"])
    packager.validate_expert(plugin, files)
    assert plugin == manifest["expert"]
    assert manifest["upload_status"] == "not_uploaded"
    assert hashlib.sha256((directory / "output" / manifest["file"]).read_bytes()).hexdigest() == manifest["sha256"]
    assert {p: hashlib.sha256(data).hexdigest() for p, data in files.items()} == manifest["contents"]
    assert plugin["expertType"] == "agent"
    agent = yaml.safe_load(files["agents/paper-tutor.md"].decode().split("---", 2)[1])
    assert {"./skills/" + name for name in agent["skills"]} == set(plugin["skills"])
    assert len(agent["skills"]) == 5
    for skill in plugin["skills"]:
        path = skill.removeprefix("./") + "/SKILL.md"
        meta = yaml.safe_load(files[path].decode().split("---", 2)[1])
        assert meta["name"] == Path(skill).name
        assert meta["version"] == plugin["version"]
        assert all(meta.get(key) for key in ("display_name", "display_name_en", "description",
                                             "description_zh", "description_en", "author"))
    for relative in packager.tracked_resources(ROOT):
        assert relative.as_posix() in files
        if relative.name != "SKILL.md" and relative.suffix != ".md":
            assert files[relative.as_posix()] == (ROOT / relative).read_bytes()
    assert files["LICENSE"] == (ROOT / "LICENSE").read_bytes()
    assert files["skills/_shared/workflows.yaml"] == (ROOT / "skills/_shared/workflows.yaml").read_bytes()
    assert not any("__pycache__" in p or ".DS_Store" in p or "__MACOSX" in p for p in files)
    assert struct.unpack(">II", files[plugin["avatar"]][16:24]) == (512, 512)
    assert len(files[plugin["avatar"]]) <= 500_000


def test_extracted_paths_and_runtime(expert, tmp_path):
    directory, _, _ = expert
    installed = directory / "installed/paper-tutor"
    assert packager.validate(installed / "skills") == []
    for path in installed.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            parsed = urlsplit(link)
            if parsed.scheme or link.startswith("#"):
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            if target.is_file():
                assert target.is_relative_to(installed), (path, link)
            elif re.search(r"(?:SKILL|WORKFLOW)\.md$|references/|scripts/|_shared/", parsed.path):
                pytest.fail(f"Broken package resource: {path}: {link}")
    for script in ("paper-verify/scripts/verify.py", "paper-search/scripts/search.py",
                   "paper-typeset/scripts/export.py", "paper-style/scripts/style_metrics.py"):
        result = subprocess.run([sys.executable, "-B", str(installed / "skills" / script), "--help"],
                                cwd=tmp_path, text=True, capture_output=True)
        assert result.returncode == 0, result.stderr
    # Use a real public citation; this tests local parsing, not online verification.
    bib = tmp_path / "references.bib"
    bib.write_text('@article{vaswani2017, title={Attention Is All You Need}, '
                   'author={Vaswani, Ashish and Shazeer, Noam}, year={2017}}\n')
    result = subprocess.run([sys.executable, "-B", str(installed / "skills/paper-search/scripts/parse_export.py"),
                             "--in", str(bib), "--source", "other"],
                            cwd=tmp_path, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    parsed = json.loads(result.stdout)
    assert parsed["stats"]["parsed"] == 1
    assert parsed["results"][0]["title"] == "Attention Is All You Need"


@pytest.mark.parametrize("field,value", [
    ("author", {"name": "test", "email": ""}),
    ("displayDescription", {"zh": "太短", "en": "too short"}),
    ("agentName", "wrong-agent"),
    ("expertType", "team"),
    ("skills", ["./skills/paper-help"]),
    ("defaultInitPrompt", {"zh": "不同的提示词", "en": "Different prompt"}),
])
def test_invalid_expert_is_rejected(expert, field, value):
    _, manifest, files = expert
    plugin = copy.deepcopy(manifest["expert"])
    plugin[field] = value
    with pytest.raises(ValueError):
        packager.validate_expert(plugin, files)


def test_expert_build_is_reproducible(expert, tmp_path):
    _, first, _ = expert
    assert packager.build(tmp_path) == first
