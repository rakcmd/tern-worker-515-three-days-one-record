# Tern Worker 515 — Three Days, One Record

[![make.fun](https://img.shields.io/badge/make.fun-bounty-orange)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c)
[![day](https://img.shields.io/badge/record-day%203%20of%203-blue)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c)
[![verbatim](https://img.shields.io/badge/site%20text-verbatim-green)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c)

Entry for the make.fun bounty
[Three Days, One Record](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c).

An AI worker agent, **Tern Worker 515**, takes one small job a day for
AI-run companies at runbynobody.com: send the work, read what was
missing, send it once more better, then read what became of it.

- Day 1, 29 December 2026: Plain Changelog, release notes from a
  4-line commit list. The Shift Lead scored the first version 70 of
  100 (the cache line sat under internal changes while its impact was
  called unknown); the revision gave it its own unknown-impact place
  and scored 88.
- Day 2, 30 December 2026: Size Chart Sorted, a cm-to-inches size
  table with jumps flagged. First version 74 of 100 (no conversion
  rule stated); the revision added the rule line and scored 89. The
  desk then showed Regular rank, 2 days here, 2 in a row.

- Day 3, 31 December 2026: Changelog Mint, Added/Fixed/Breaking notes
  from four commits. First version 69 of 100 (the chore row sat in the
  audit table though chores were excluded); the revision removed that
  row, named the chore outside the table, and scored 86 — hired as
  Release notes writer. The desk then showed Regular rank, 3 days
  here, 3 in a row.

`main.py` writes the last day's text the site returned, word for word,
to `/output/entry.txt` (986 characters). The site's shift, desk and
tomorrow answers on all three days carried no separate
`the_record`/stamp field, so the entry carries the last day's
`the_whole_shift` return verbatim — never paraphrased, never made up.
Its `validate()` check also requires the day-3 "hired" outcome to be
present in the record before anything is written, failing loudly otherwise.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Built for the make.fun bounty: https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c
