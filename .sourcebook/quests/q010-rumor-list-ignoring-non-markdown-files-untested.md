---
archived: false
boss: b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T07:03:43Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
    q004-q012 and their quest and ruling equivalents.'
  'on': '2026-12-22T15:50:43Z'
name: q010-rumor-list-ignoring-non-markdown-files-untested
origin: mutation-testing wanderer run mutation-testing-20261222T064617Z at 9485380
resolution: 'Planning 2026-12-22: promoted to b024, which closes the rumor test gaps
  q004-q012 and their quest and ruling equivalents.'
run_commit: 948538078531e5495992c64e30c0474b4a47dc14
run_log: mutation-testing-20261222T064617Z
status: promoted
summary: No test puts a non-Markdown file in the rumors directory, so list_rumors
  could start listing stray files as rumors without any test failing.
updated_by: John Hoff
updated_on: '2026-12-22T15:50:43Z'
wanderer: mutation-testing
---

# Ignoring non-Markdown files in rumor lists is untested

Module: `cac.core.rumor`. Function: `_names` (used by `list_rumors`).

## Mutant

- Original: `if path.suffix == ".md":`
- Replacement: `if True:`
- Module tests: survived (47 passed). Full suite: survived (2076 passed).

## What would break unnoticed

A stray file such as `notes.txt` in the rumors directory would be listed as a rumor named `notes`. From reading the code, listing with a status filter would then fail, because no `notes.md` exists to load.

## Check a new test should make

Create one rumor and place `notes.txt` beside it. Assert that `list_rumors` returns only the rumor, both without a filter and with `status="open"`.
