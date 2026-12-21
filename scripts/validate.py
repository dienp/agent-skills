"""Check installable skill folders, metadata and local Markdown links."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def check(condition, location, message):
    if not condition:
        raise ValueError(f"{location.relative_to(ROOT)}: {message}")


def links(path, boundary):
    content = path.read_text(encoding="utf-8")
    for href in re.findall(r"\]\(([^)\s]+)\)", content):
        url = urlsplit(href)
        if url.scheme or not url.path:
            continue
        dest = (path.parent / unquote(url.path)).resolve()
        check(dest.is_relative_to(boundary), path, f"link escapes package: {href}")
        check(dest.exists(), path, f"missing link target: {href}")


def validate(folder):
    entry = folder / "SKILL.md"
    check(entry.is_file(), entry, "missing SKILL.md")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.+)", entry.read_text(encoding="utf-8"), re.S)
    check(match and match[2].strip(), entry, "expected YAML frontmatter and instructions")
    meta = yaml.safe_load(match[1])
    check(isinstance(meta, dict), entry, "expected a metadata mapping")
    name = folder.name
    check(len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name),
          entry, "use a lowercase kebab-case directory name")
    check(meta.get("name") == name, entry, "name must match the directory")
    desc = meta.get("description")
    check(isinstance(desc, str) and desc.strip() and len(desc) <= 1024,
          entry, "expected a description of 1–1024 characters")

    ui = folder / "agents" / "openai.yaml"
    if ui.is_file():
        interface = yaml.safe_load(ui.read_text(encoding="utf-8"))["interface"]
        check(interface["display_name"].strip(), ui, "empty display name")
        check(25 <= len(interface["short_description"]) <= 64, ui, "invalid short description")
        check(f"${name}" in interface["default_prompt"], ui, "missing skill mention")

    for doc in folder.rglob("*.md"):
        links(doc, folder)
    print(f"Validated {name}")


if __name__ == "__main__":
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    check(folders, SKILLS, "no skills found")
    for folder in folders:
        validate(folder)
    for doc in [*ROOT.glob("*.md"), *(ROOT / "examples").rglob("*.md")]:
        links(doc, ROOT)
