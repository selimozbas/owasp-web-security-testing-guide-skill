#!/usr/bin/env python3
"""Build the OWASP Web Security Testing Guide skill from an upstream checkout.

Usage:
    git clone --depth 1 https://github.com/OWASP/wstg.git /tmp/wstg
    python3 scripts/build.py /tmp/wstg

The script copies the guide's chapters into the skill's references/ folder,
regenerates the checklist and the test index inside SKILL.md, and records
the upstream commit it was built from.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "owasp-web-security-testing-guide"
REFS = SKILL / "references"
INDEX_START = "<!-- BEGIN GENERATED TEST INDEX -->"
INDEX_END = "<!-- END GENERATED TEST INDEX -->"

# Chapters copied from upstream document/ (front matter 00-02 is skipped).
SKIP_CHAPTERS = {"00-Foreword", "01-About", "02-Introduction"}

IMAGE_RE = re.compile(r"!\[([^\]]*)\]\((?:\.\./)*[^)]*images/[^)]*\)")
ID_RE = re.compile(r"^\|\s*(WSTG-[A-Z]+-\d+(?:\.\d+)?)\s*\|", re.M)


def strip_images(text: str) -> str:
    """Images are not bundled; keep the alt text so context survives."""
    return IMAGE_RE.sub(lambda m: f"*[Figure omitted: {m.group(1) or 'see upstream guide'}]*", text)


def copy_chapters(src_doc: Path) -> dict[str, Path]:
    if REFS.exists():
        shutil.rmtree(REFS)
    REFS.mkdir(parents=True)
    id_to_file: dict[str, Path] = {}
    for chapter in sorted(p for p in src_doc.iterdir() if p.is_dir()):
        if chapter.name in SKIP_CHAPTERS:
            continue
        for md in sorted(chapter.rglob("*.md")):
            rel = md.relative_to(src_doc)
            dest = REFS / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            text = strip_images(md.read_text(encoding="utf-8"))
            dest.write_text(text, encoding="utf-8")
            m = ID_RE.search(text)
            if m:
                id_to_file[m.group(1)] = dest.relative_to(SKILL)
    return id_to_file


def build_checklist(checklist: dict) -> str:
    lines = [
        "# OWASP WSTG Test Checklist",
        "",
        "Generated from the upstream `checklists/checklist.json`. Use it to plan coverage",
        "and to track status per test. Columns: ID, test, objectives, status, notes.",
        "",
    ]
    for cat_name, cat in checklist["categories"].items():
        lines += [f"## {cat['id']} — {cat_name}", "", "| ID | Test | Objectives | Status | Notes |", "|---|---|---|---|---|"]
        for t in cat["tests"]:
            obj = "<br>".join(o.replace("|", "\\|") for o in t.get("objectives", []))
            lines.append(f"| {t['id']} | {t['name']} | {obj} | Not started | |")
        lines.append("")
    return "\n".join(lines)


def build_index(checklist: dict, id_to_file: dict[str, Path]) -> str:
    out = [INDEX_START, ""]
    missing = []
    for cat_name, cat in checklist["categories"].items():
        out += [f"### {cat['id']} — {cat_name}", "", "| ID | Test | File |", "|---|---|---|"]
        for t in cat["tests"]:
            f = id_to_file.get(t["id"])
            if f is None:
                missing.append(t["id"])
                out.append(f"| {t['id']} | {t['name']} | (see upstream) |")
            else:
                out.append(f"| {t['id']} | {t['name']} | `{f.as_posix()}` |")
        out.append("")
    out.append(INDEX_END)
    if missing:
        print("warning: no file found for " + ", ".join(missing), file=sys.stderr)
    return "\n".join(out)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    upstream = Path(sys.argv[1]).resolve()
    src_doc = upstream / "document"
    checklist = json.loads((upstream / "checklists" / "checklist.json").read_text(encoding="utf-8"))

    id_to_file = copy_chapters(src_doc)
    (REFS / "checklist.md").write_text(build_checklist(checklist), encoding="utf-8")

    skill_md = SKILL / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(INDEX_START) + ".*?" + re.escape(INDEX_END), re.S)
    text = pattern.sub(lambda _: build_index(checklist, id_to_file), text)
    skill_md.write_text(text, encoding="utf-8")

    commit = subprocess.run(
        ["git", "-C", str(upstream), "log", "-1", "--format=%H %cs"],
        capture_output=True, text=True, check=False,
    ).stdout.strip()
    (ROOT / "UPSTREAM_VERSION").write_text(
        f"source: https://github.com/OWASP/wstg\ncommit: {commit}\n", encoding="utf-8"
    )
    print(f"built {len(id_to_file)} tests from {commit or 'unknown commit'}")


if __name__ == "__main__":
    main()
