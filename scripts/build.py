#!/usr/bin/env python3
"""Build portable distributions of the Logo Identity Framework skill.

Outputs (all generated, do not edit by hand):
  dist/SKILL.md                     all-in-one skill + reference library
  dist/instructions-compact.md      behavior layer for size-limited instruction boxes
  dist/INSTALL.md                   copy of the root install guide
  dist/PASTE-PROMPT.md              full skill wrapped as one copy-paste chat prompt
  dist/PASTE-PROMPT-SHORT.md        compact skill wrapped as one copy-paste chat prompt
  dist/logo-identity-framework.zip  canonical multi-file skill (Claude / Gemini / agents)

Usage:
  python3 scripts/build.py
"""

from __future__ import annotations

import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "logo-identity-framework"
PORTABLE_DIR = ROOT / "portable"
DIST = ROOT / "dist"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()

APPENDICES = [
    ("A", "references/frameworks-guide.md"),
    ("B", "references/presentation-spec.md"),
    ("C", "references/logo-prompt-patterns.md"),
    ("D", "templates/keyword-expansion-tables.md"),
    ("E", "templates/slide-deck-blueprint.md"),
]

# Files and extensions rejected by claude.ai / Gemini Apps skill uploads.
UNSUPPORTED_SUFFIXES = {
    ".ds_store", ".pyc", ".zip", ".tar", ".7z", ".rar", ".gz", ".tgz",
    ".doc", ".xls", ".ppt", ".raw", ".mp3", ".mp4", ".mov",
}
MAX_SKILL_FILES = 100
MAX_SKILL_BYTES = 100 * 1024 * 1024
MAX_INSTRUCTIONS_CHARS = 8000


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def split_frontmatter(text: str) -> tuple[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.S)
    if not match:
        fail("SKILL.md is missing YAML frontmatter")
    return match.group(1).strip(), match.group(2)


def demote(markdown: str, levels: int = 1) -> str:
    """Push every ATX heading down by `levels` so it nests under a new parent."""
    shifted = []
    for line in markdown.splitlines():
        if re.match(r"^#{1,6} ", line):
            line = "#" * levels + line
        shifted.append(line)
    return "\n".join(shifted).strip() + "\n"


def strip_title(markdown: str) -> tuple[str, str]:
    lines = markdown.lstrip("\n").splitlines()
    title = ""
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        lines = lines[1:]
    return title, "\n".join(lines).strip()


def build_all_in_one(compact: str, skill_body: str) -> str:
    frontmatter, _ = split_frontmatter((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
    _, method = strip_title(skill_body)

    appendix_blocks = []
    for letter, rel_path in APPENDICES:
        text = (SKILL_DIR / rel_path).read_text(encoding="utf-8")
        title, body = strip_title(text)
        appendix_blocks.append(
            f"## Appendix {letter} — {title}\n\n"
            f"*Source: `{rel_path}`*\n\n"
            f"{demote(body)}\n"
        )

    mapping = "\n".join(
        f"| `{rel_path}` | Appendix {letter} |" for letter, rel_path in APPENDICES
    )

    return (
        f"---\n{frontmatter}\n---\n\n"
        f"> **Portable single-file edition (v{VERSION}).** This file is the complete skill. "
        f"Paths such as `references/frameworks-guide.md` resolve to the appendices at the end; "
        f"the multi-file ZIP in this repository is equivalent. Wherever the full method below "
        f"mentions generating images, the operating rules win: inline SVG is the deliverable and "
        f"image prompts are optional previews.\n\n"
        f"{compact.strip()}\n\n"
        f"---\n\n"
        f"## Full Method\n\n"
        f"{demote(method).strip()}\n\n"
        f"---\n\n"
        f"## Appendices\n\n"
        f"Use these when a step calls for a reference file or an exact output schema.\n\n"
        f"| Referenced file | Section |\n| :--- | :--- |\n{mapping}\n\n"
        f"{''.join(block + chr(10) for block in appendix_blocks)}"
    )


def build_zip(destination: Path) -> list[Path]:
    files = sorted(
        path for path in SKILL_DIR.rglob("*")
        if path.is_file() and path.name not in {".DS_Store"}
    )
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, Path(SKILL_DIR.name) / path.relative_to(SKILL_DIR))
    return files


def validate(files: list[Path], all_in_one: str, compact: str, archive: Path) -> None:
    frontmatter, _ = split_frontmatter((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
    name_value = re.search(r"^name:\s*(.+)$", frontmatter, re.M).group(1).strip()
    description_value = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    if not description_value:
        fail("frontmatter is missing a description")
    description_text = description_value.group(1).strip()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name_value) or len(name_value) > 64:
        fail(f"invalid skill name: {name_value!r}")
    if name_value != SKILL_DIR.name:
        fail("skill name must match its folder name")
    if not 0 < len(description_text) <= 1024:
        fail(f"description must be 1-1024 characters, got {len(description_text)}")
    if len(compact) > MAX_INSTRUCTIONS_CHARS:
        fail(f"instructions-compact.md is {len(compact)} chars (limit {MAX_INSTRUCTIONS_CHARS})")

    referenced = set(re.findall(r"(?:references|templates)/[\w.-]+\.md", all_in_one))
    for rel_path in sorted(referenced):
        if not (SKILL_DIR / rel_path).is_file():
            fail(f"SKILL.md references a missing file: {rel_path}")

    if (SKILL_DIR / "SKILL.md").stat().st_size > 10 * 1024 * 1024:
        fail("SKILL.md exceeds the 10 MB skill limit")
    if len(files) > MAX_SKILL_FILES:
        fail(f"skill package has {len(files)} files (limit {MAX_SKILL_FILES})")

    total = 0
    for path in files:
        suffix = path.suffix.lower()
        if path.name == ".DS_Store" or suffix in UNSUPPORTED_SUFFIXES:
            fail(f"unsupported file in skill package: {path.relative_to(ROOT)}")
        total += path.stat().st_size
    if total > MAX_SKILL_BYTES:
        fail("skill package exceeds 100 MB")

    with zipfile.ZipFile(archive) as package:
        top_levels = {Path(item).parts[0] for item in package.namelist()}
        if top_levels != {SKILL_DIR.name}:
            fail("ZIP must contain the skill folder at its root")

    print(f"  name        {name_value}")
    print(f"  description {len(description_text)} chars")
    print(f"  package     {len(files)} files, {total / 1024:.1f} KB")
    print(f"  compact     {len(compact)} chars (limit {MAX_INSTRUCTIONS_CHARS})")
    print(f"  all-in-one  {len(all_in_one)} chars")


PASTE_HEADER = """IDENTITYFRAMEWORK SKILL - run this now.

Everything between the BEGIN and END lines below is the IdentityFramework skill. Adopt it as your operating instructions for this whole conversation. You do not need to open any link: the complete skill is included here.

Start Guided Mode immediately:
- Do not summarize these instructions and do not ask whether to begin.
- Reply in this language: Bahasa Indonesia (switch if I answer in another language).
- First message: a welcome of 3 sentences or fewer, then ask Q1 Brand Basics.
- Then Q2 Creative Brief, Q3 Visual Direction (skippable), Q4 Sub-brands (skippable), one question per message.
- Confirm my inputs, then run Steps 1 to 4, one per message, ending each with "continue or revise?". Offer the Step 5 deck at the end.
- The logo is designed from scratch. Never ask about an existing logo or brand audit.

===== BEGIN IDENTITYFRAMEWORK SKILL =====

"""
PASTE_FOOTER = """

===== END IDENTITYFRAMEWORK SKILL =====

Start now: welcome me and ask Q1.
"""


def main() -> None:
    DIST.mkdir(exist_ok=True)
    compact = (PORTABLE_DIR / "instructions-compact.md").read_text(encoding="utf-8")
    skill_body = split_frontmatter((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))[1]
    all_in_one = build_all_in_one(compact, skill_body)

    (DIST / "SKILL.md").write_text(all_in_one, encoding="utf-8")
    (DIST / "instructions-compact.md").write_text(compact, encoding="utf-8")
    shutil.copyfile(ROOT / "INSTALL.md", DIST / "INSTALL.md")
    (DIST / "PASTE-PROMPT.md").write_text(PASTE_HEADER + all_in_one + PASTE_FOOTER, encoding="utf-8")
    (DIST / "PASTE-PROMPT-SHORT.md").write_text(PASTE_HEADER + compact + PASTE_FOOTER, encoding="utf-8")

    archive = DIST / "logo-identity-framework.zip"
    files = build_zip(archive)

    print(f"Built v{VERSION}")
    validate(files, all_in_one, compact, archive)
    for path in sorted(DIST.iterdir()):
        print(f"  dist/{path.name}  {path.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
