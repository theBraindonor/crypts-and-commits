---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-22T16:56:13Z'
history: []
name: r028-repeated-resolution-untested
origin: Independent review of c020/e001, 2026-12-22
resolution: null
status: open
summary: Tests may not check that a resolved rumor, quest or ruling cannot be given
  the same resolution again without reopening, such as dismissing a dismissed rumor.
  Seen by reading the module tests only; no mutant was run. c020/e001 covers resolving
  a record a second, different way, not this case.
updated_by: John Hoff
updated_on: '2026-12-22T16:56:13Z'
---

## Observation

While reviewing c020/e001, the independent reviewer read the core module tests and found none for repeating a resolution from its own status:

- dismissing a dismissed rumor or quest;
- promoting a promoted rumor or quest;
- noting a noted ruling.

The source refuses all of these today, because each operation accepts only an `open` (or, for rulings, `recorded`) record. If that guard were loosened, a repeat could overwrite the stored resolution, or the boss link for a promotion, and add another history entry without a reopen.

This comes from reading the tests. No mutant was run, and CLI or MCP tests might already catch some of these cases.

Canonizing a canonized ruling is already tested in `test_dispositions_require_recorded`.

## Suggested handling

Confirm each case with `mutant_check.py --full` before writing tests. A small addition to the tests from c020/e001 would probably be enough.
