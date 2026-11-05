#!/usr/bin/env python3
"""Build one WorkBuddy expert with five skills and one shared resource tree."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import zipfile

from package_workbuddy import METADATA, ROOT, adapt_links, split_skill, tracked_resources
from validate_commands import registry_names, validate

SOURCE = ROOT / "packaging/workbuddy"
EXPERT_REQUIRED = ("name", "version", "description", "author", "agents", "expertType",
                   "agentName", "displayName", "profession", "displayDescription", "avatar",
                   "categoryId", "defaultInitPrompt", "plugin", "tags", "quickPrompts")


def validate_expert(plugin: dict, files: dict[str, bytes]) -> None:
    missing = [key for key in EXPERT_REQUIRED if not plugin.get(key)]
    if missing:
        raise ValueError(f"Missing expert fields: {missing}")
    if plugin["expertType"] != "agent" or "teamInfo" in plugin:
        raise ValueError("Expected a single Agent expert")
    name = plugin["name"]
    if not re.fullmatch(r"[a-z]+(?:-[a-z]+)*", name) or plugin["plugin"] != name:
        raise ValueError("Invalid expert/plugin name")
    if not re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]):
        raise ValueError("Invalid expert version")
    author = plugin["author"]
    if not author.get("name") or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", author.get("email", "")):
        raise ValueError("Author name and a real contact email are required")
    for key in ("displayName", "profession", "displayDescription", "defaultInitPrompt"):
        if not all(isinstance(plugin[key].get(lang), str) and plugin[key][lang].strip()
                   for lang in ("zh", "en")):
            raise ValueError(f"Missing bilingual field: {key}")
    if not 40 <= len(plugin["displayDescription"]["zh"]) <= 50:
        raise ValueError("Chinese market description must contain 40–50 characters")
    for key in ("tags", "quickPrompts"):
        if len(plugin[key]) != 3 or not all(item.get("zh") and item.get("en") for item in plugin[key]):
            raise ValueError(f"Expected three bilingual {key}")
    if plugin["defaultInitPrompt"] != plugin["quickPrompts"][0]:
        raise ValueError("Default prompt must equal first quick prompt")
    if plugin["categoryId"] != "15-Education":
        raise ValueError("Expected Education category")
    if plugin["agents"] != [f"./agents/{plugin['agentName']}.md"]:
        raise ValueError("Agent path must match agentName")
    agent_path = plugin["agents"][0].removeprefix("./")
    if agent_path not in files:
        raise ValueError("Missing Agent definition")
    agent = files[agent_path].decode("utf-8")
    header, _ = split_skill(agent)
    if header.get("name") != plugin["agentName"] or "tools" in header:
        raise ValueError("Invalid Agent name or unsupported tools override")
    for key in ("description", "displayName", "profession", "skills"):
        if not header.get(key):
            raise ValueError(f"Missing Agent field: {key}")
    for key in ("displayName", "profession"):
        if json.loads(header[key]) != plugin[key]:
            raise ValueError(f"Agent/plugin {key} mismatch")
    discovered = {p for p in files if p.endswith("/SKILL.md")}
    expected = {path.removeprefix("./") + "/SKILL.md" for path in plugin["skills"]}
    if len(expected) != 5 or discovered != expected:
        raise ValueError("Expected exactly the five declared skills")
    if set(json.loads(header["skills"])) != {Path(p).parent.name for p in expected}:
        raise ValueError("Agent skill names do not match bundled skill paths")
    avatar = files.get(plugin["avatar"], b"")
    if (len(avatar) < 24 or len(avatar) > 500_000 or avatar[:8] != b"\x89PNG\r\n\x1a\n"
            or struct.unpack(">II", avatar[16:24]) != (512, 512)):
        raise ValueError("Avatar must be a 512x512 PNG under 500 KB")


def build(output: Path, root: Path = ROOT, source: Path = SOURCE) -> dict:
    root = root.resolve()
    errors = validate(root / "skills")
    if errors:
        raise ValueError("\n".join(errors))
    public = registry_names(root / "skills/_shared/commands.yaml")
    catalog = json.loads(METADATA.read_text(encoding="utf-8"))
    if set(catalog) != public:
        raise ValueError("Market metadata does not match skill registry")
    core = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    version = core["version"]
    if (root / "skills/_shared/VERSION").read_text().strip() != version:
        raise ValueError("Suite version mismatch")
    plugin = json.loads((source / "expert.json").read_text(encoding="utf-8"))
    plugin.update(version=version, skills=[f"./skills/{name}" for name in sorted(public)],
                  homepage=core["homepage"], license=core["license"])
    plugin["defaultInitPrompt"] = plugin["quickPrompts"][0]
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    files = {}
    for relative in tracked_resources(root):
        path = root / relative
        content = path.read_bytes()
        if path.suffix == ".md":
            text = content.decode("utf-8")
            if path.name == "SKILL.md":
                original, body = split_skill(text)
                name = original["name"]
                if name != path.parent.name or original["version"] != version:
                    raise ValueError(f"Skill identity/version mismatch: {relative}")
                metadata = {"name": name, "description": original["description"],
                            "display_name": original["displayName"], **catalog[name],
                            "version": version, "author": plugin["author"]["name"]}
                header = "\n".join(f"{key}: " + (value if key == "name" else json.dumps(value, ensure_ascii=False))
                                   for key, value in metadata.items())
                text = f"---\n{header}\n---\n\n{body}"
            content = adapt_links(text, path, root, revision, rename_entries=False).encode("utf-8")
        files[relative.as_posix()] = content
    for relative in ("agents/paper-tutor.md", "avatars/expert.png", "README.md"):
        files[relative] = (source / relative).read_bytes()
    files["LICENSE"] = (root / "LICENSE").read_bytes()
    files[".codebuddy-plugin/plugin.json"] = (json.dumps(plugin, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    validate_expert(plugin, files)
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{plugin['name']}-expert-{version}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path, content in sorted(files.items()):
            info = zipfile.ZipInfo(f"{plugin['name']}/{path}", date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            zf.writestr(info, content)
    manifest = {"file": archive.name, "bytes": archive.stat().st_size, "files": len(files),
                "version": version, "source_commit": revision, "upload_status": "not_uploaded",
                "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(), "expert": plugin,
                "contents": {path: hashlib.sha256(content).hexdigest() for path, content in sorted(files.items())}}
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "SHA256SUMS.txt").write_text(f"{manifest['sha256']}  {archive.name}\n", encoding="utf-8")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/workbuddy-expert")
    args = parser.parse_args()
    result = build(args.output)
    print(f"{result['file']}: {result['bytes']} bytes, {result['files']} files")
    print(f"SHA256: {result['sha256']}")
    print(f"Prepared one expert with five skills; not uploaded. Output: {args.output.resolve()}")


if __name__ == "__main__":
    main()
