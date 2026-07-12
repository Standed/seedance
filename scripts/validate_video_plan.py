#!/usr/bin/env python3
"""Check that a route-specific Seedance video plan contains its production essentials."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROUTE_HEADINGS = {
    "short-video": ("Audience", "Hook", "Proof", "Payoff"),
    "marketing": ("Approved facts and assets", "Audience problem", "Proof", "Action"),
    "talking-head": ("Source script", "B-roll and evidence", "Edit purpose"),
    "product-demo": ("Feature facts", "Viewer question", "Demo action", "Proof"),
    "narrative": ("Scene ledger", "Clip plan"),
}
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().lower())


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Seedance route-specific video plan.")
    parser.add_argument("--route", choices=ROUTE_HEADINGS, required=True)
    parser.add_argument("plan", type=Path, help="Markdown plan built from the matching route template")
    args = parser.parse_args()

    text = args.plan.read_text(encoding="utf-8")
    headings = {normalize(match.group(1)) for match in HEADING_RE.finditer(text)}
    required = ROUTE_HEADINGS[args.route]
    missing = [heading for heading in required if normalize(heading) not in headings]

    for heading in missing:
        print(f"ERROR: Missing heading: {heading}")
    print(f"Checked {args.route}: {len(missing)} missing required heading(s).")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
