#!/usr/bin/env python3
"""Check that a Seedance short-drama prompt pack carries its continuity contract."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = ("References", "Start state", "Camera and action", "Dialogue and sound", "End state")
CLIP_RE = re.compile(r"^##\s+Clip\s+(.+?)\s*$", re.MULTILINE | re.IGNORECASE)
HEADING_RE = re.compile(r"^###\s+(.+?)\s*$", re.MULTILINE)


def clip_blocks(text: str) -> list[tuple[str, str]]:
    matches = list(CLIP_RE.finditer(text))
    return [
        (match.group(1), text[match.end() : matches[index + 1].start() if index + 1 < len(matches) else len(text)])
        for index, match in enumerate(matches)
    ]


def sections(block: str) -> dict[str, str]:
    headings = list(HEADING_RE.finditer(block))
    return {
        match.group(1).strip().lower(): block[match.end() : headings[index + 1].start() if index + 1 < len(headings) else len(block)].strip()
        for index, match in enumerate(headings)
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Seedance short-drama Markdown prompt pack.")
    parser.add_argument("prompt_pack", type=Path, help="Markdown file containing one or more '## Clip N' sections")
    args = parser.parse_args()
    text = args.prompt_pack.read_text(encoding="utf-8")
    blocks = clip_blocks(text)
    if not blocks:
        print("ERROR: No '## Clip N' sections found.")
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    for clip_id, block in blocks:
        found = sections(block)
        for heading in REQUIRED:
            content = found.get(heading.lower(), "")
            if not content:
                errors.append(f"Clip {clip_id}: missing or empty '### {heading}'.")
        start = found.get("start state", "")
        end = found.get("end state", "")
        if start and len(start.split()) < 5:
            warnings.append(f"Clip {clip_id}: start state is unusually brief; check positions and props.")
        if end and len(end.split()) < 5:
            warnings.append(f"Clip {clip_id}: end state is unusually brief; it may not support the next clip.")

    for message in errors:
        print(f"ERROR: {message}")
    for message in warnings:
        print(f"WARNING: {message}")
    print(f"Checked {len(blocks)} clip(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
