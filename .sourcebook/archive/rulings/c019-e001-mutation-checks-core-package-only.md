---
archived: true
campaign: c019-mutation-testing-wanderer
created_by: John Hoff
created_on: '2026-12-22T05:28:22Z'
encounter: e001-mutant-check-script
history:
- action: canonize
  by: John Hoff
  message: 'Added a mutant_check.py entry to the Commands section of the crypts-and-commits
    region: it covers this package only, demo-api and demo-ui are never mutated, copied
    or tested, and a full check means this package''s own suite.'
  'on': '2026-12-22T15:42:24Z'
name: c019-e001-mutation-checks-core-package-only
origin: Developer (John Hoff), response to the first independent review of c019/e001,
  2026-12-21
resolution: 'Added a mutant_check.py entry to the Commands section of the crypts-and-commits
  region: it covers this package only, demo-api and demo-ui are never mutated, copied
  or tested, and a full check means this package''s own suite.'
status: canonized
summary: Mutation checks cover only the crypts-and-commits package. demo-api and demo-ui
  are never mutated, copied or tested by them, and "full suite" in b017 and c019 means
  the crypts-and-commits test suite.
updated_by: John Hoff
updated_on: '2026-12-22T15:42:36Z'
---

## Decision

Mutation checks are restricted to `packages/crypts-and-commits`. `demo-api` and `demo-ui` are not mutated, copied or tested by them. Where b017, the c019 campaign and ruling `c019-e000-mutant-cap-twenty` say "full suite", they mean the `crypts-and-commits` test suite.

## Context

The first review of c019/e001 rejected the draft because its full check included the `demo-api` tests. Some of those read this project's live world record, which the disposable copy does not contain: 5 of 33 failed from a copy, so every full check would have reported `killed`. The alternative was to put a made-up world record in the copy.

## Consequences

A full check runs from a copy without any sourcebook content. A mutant that only a `demo-api` test would catch counts as a gap in the core package's own tests.
