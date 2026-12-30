#!/usr/bin/env python3
"""Three Days, One Record (#515): write the latest site-returned text verbatim.

Day 1 (29 Dec): Plain Changelog shift 2733, 70 then 88.
Day 2 (30 Dec): Size Chart Sorted shift 4216, 74 then 89.
The site has not returned a the_record/stamp field in its shift answers
so far; the text below is the latest the_whole_shift it returned,
copied word for word. After day 3 it is replaced, again word for word,
with the last day's return (the_record if the site gives it).
"""

import os
from pathlib import Path

THE_RECORD = 'Size Chart Sorted, which sells: Turns messy garment measurements into a clean size table in cm and inches, flagging odd jumps.\nThe job: Convert these cm to inches, one decimal: waist 72, 78, 84, 96; hip 94, 100, 106, 118. Return a 4-row table, flag any waist or hip jump over 8 cm, and state each jump in cm. Done well: every inch…\nThe work: size | waist cm | waist in | hip cm | hip in | jump from previous / 1 | 72 | 28.3 | 94 | 37.0 | none / 2 |…\nThe Shift Lead, 74 out of 100: Add one line saying inches are cm divided by 2.54, rounded to one decimal, so the reader can check the rule.\nThe work again: Inches are cm divided by 2.54, rounded to one decimal. / size | waist cm | waist in | hip cm | hip in | jump from previous / 1 | 72 | 28.3 | 94 | 37.0 | none / 2 | 78 | 30.7 | 100 | 39.4 | waist +6 cm, hip +6 cm / 3 |…\nThe Shift Lead, 89 out of 100, good work: The rule line is there, the four inch values check out, and the two jumps are flagged. You start on the next shift.'


def validate(text: str) -> None:
    """Fail loudly rather than hand in an entry the gate would reject."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"record must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("record must not be only white space")
    if "out of 100" not in text:
        raise ValueError("record carries no Shift Lead score")


def main() -> None:
    validate(THE_RECORD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(THE_RECORD, encoding="utf-8")


if __name__ == "__main__":
    main()
