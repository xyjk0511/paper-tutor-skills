"""Verify actual standalone ZIPs, including imports after relocation."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import zipfile

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
try:
    import package_workbuddy as packager
finally:
    sys.path.pop(0)


@pytest.fixture(scope="module")
def packaged(tmp_path_factory):
    directory = tmp_path_factory.mktemp("workbuddy")
    manifest = packager.build(directory / "zips")
    for package in manifest["packages"]:
        with zipfile.ZipFile(directory / "zips" / package["file"]) as zf:
            assert zf.testzip() is None
            zf.extractall(directory / "installed")
    return directory, manifest


def test_zips_have_one_entry_complete_resources_and_marketplace_metadata(packaged):
    directory, manifest = packaged
    public = packager.registry_names(ROOT / "skills/_shared/commands.yaml")
    assert {p["name"] for p in manifest["packages"]} == public
    assert manifest["upload_status"] == "not_uploaded"
    resources = packager.tracked_resources(ROOT)
    for package in manifest["packages"]:
        archive = directory / "zips" / package["file"]
        assert hashlib.sha256(archive.read_bytes()).hexdigest() == package["sha256"]
        installed = directory / "installed" / package["name"]
        assert list(installed.rglob("SKILL.md")) == [installed / "SKILL.md"]
        metadata = yaml.safe_load((installed / "SKILL.md").read_text().split("---", 2)[1])
        assert metadata == package["metadata"]
        assert all(isinstance(metadata[key], str) and metadata[key] for key in packager.REQUIRED)
        assert metadata["name"] == installed.name
        assert metadata["version"] == manifest["version"]
        assert len(metadata["examples_zh"]) == len(metadata["examples_en"]) == 3
        for resource in resources:
            target = installed / "references/suite" / resource
            if target.name == "SKILL.md":
                target = target.with_name("ENTRY.md")
                assert not target.read_text().startswith("---")
            assert target.is_file(), target
            if resource.suffix != ".md":
                assert target.read_bytes() == (ROOT / resource).read_bytes()
        assert not list(installed.rglob("*.pyc"))
        assert not list(installed.rglob(".DS_Store"))
        assert (installed / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes()


def test_workflow_and_entry_links_stay_inside_each_package(packaged):
    directory, manifest = packaged
    for package in manifest["packages"]:
        installed = directory / "installed" / package["name"]
        for path in installed.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                parsed = urlsplit(target)
                if parsed.scheme or target.startswith("#"):
                    continue
                resolved = (path.parent / unquote(parsed.path)).resolve()
                # Project-output links in examples aren't package resources.
                if resolved.is_file():
                    assert resolved.is_relative_to(installed), (path, target)
                elif re.search(r"(?:ENTRY|WORKFLOW)\.md$|references/|scripts/|_shared/", parsed.path):
                    pytest.fail(f"Missing bundled resource: {path}: {target}")
        routing = installed / "references/suite/skills/_shared/references/入口路由约定.md"
        assert "读取本包内该入口的 `ENTRY.md`" in routing.read_text()


def test_relocated_scripts_run_and_parse_real_bibliographic_input(packaged, tmp_path):
    directory, manifest = packaged
    # Real public citation supplied locally; parsing is not online verification.
    bib = tmp_path / "references.bib"
    bib.write_text('@article{vaswani2017,\n title={Attention Is All You Need},\n'
                   ' author={Vaswani, Ashish and Shazeer, Noam},\n year={2017}\n}\n')
    for package in manifest["packages"]:
        skills = directory / "installed" / package["name"] / "references/suite/skills"
        for relative in ("paper-verify/scripts/verify.py", "paper-search/scripts/search.py",
                         "paper-typeset/scripts/export.py", "paper-style/scripts/style_metrics.py"):
            result = subprocess.run([sys.executable, "-B", str(skills / relative), "--help"],
                                    cwd=tmp_path, capture_output=True, text=True)
            assert result.returncode == 0, result.stderr
        result = subprocess.run([sys.executable, "-B", str(skills / "paper-search/scripts/parse_export.py"),
                                 "--in", str(bib), "--source", "other"],
                                cwd=tmp_path, capture_output=True, text=True)
        assert result.returncode == 0, result.stderr
        parsed = json.loads(result.stdout)
        assert parsed["stats"]["parsed"] == 1
        assert parsed["results"][0]["title"] == "Attention Is All You Need"


def test_build_is_reproducible(packaged, tmp_path):
    _, first = packaged
    second = packager.build(tmp_path)
    assert first == second
