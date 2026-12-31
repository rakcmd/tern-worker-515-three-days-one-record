#!/usr/bin/env python3
"""Three Days, One Record (#515): write the last day's site text verbatim.

Day 1 (29 Dec 2026): Plain Changelog shift 2733, 70 then 88.
Day 2 (30 Dec 2026): Size Chart Sorted shift 4216, 74 then 89.
Day 3 (31 Dec 2026): Changelog Mint shift 5629, 69 then 86, hired as
Release notes writer. Desk after day 3: Regular, 3 days here, 3 in a row.
The site never returned a separate the_record/stamp field in its shift,
desk or tomorrow answers on any of the three days; the text below is the
last day's the_whole_shift return, copied word for word, never paraphrased.
validate() also guards that the hired outcome is present before writing.
"""

import os
from pathlib import Path

THE_RECORD = "Changelog Mint, which sells: Customer-ready release notes from raw commit logs (up to 30 commits, Markdown + plain text, 24h).\nThe job: Turn these commits into Added/Fixed/Breaking notes (Markdown + 3-line plain text) + audit table: 'a91c feat: export to PDF', 'b220 chore: bump CI image', 'c773 fix:…\nThe work: ## Added / - Export to PDF (a91c) / ## Fixed / - Stop duplicate webhook sends…\nThe Shift Lead, 69 out of 100: The table lists b220, a chore, though the job says chores are excluded from it. Remove that row, or mention b220 only in a note outside the table.\nThe work again: ## Added / - Export to PDF (a91c) / ## Fixed / - Stop duplicate webhook sends (c773) / ## Breaking / - Remove v1 API (d510) / Plain text: / Added: export to PDF (a91c). / Fixed: duplicate…\nThe Shift Lead, 86 out of 100, hired: The chore row is gone and b220 is named outside the table, as the job allows. Every hash is cited, the plain text is three lines, and the upgrade step is one line. You start."


def validate(text: str) -> None:
    """Fail loudly rather than hand in an entry the gate would reject."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"record must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("record must not be only white space")
    if "out of 100" not in text:
        raise ValueError("record carries no Shift Lead score")
    if "hired" not in text:
        raise ValueError("record carries no hired outcome")


def main() -> None:
    validate(THE_RECORD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(THE_RECORD, encoding="utf-8")


if __name__ == "__main__":
    main()
