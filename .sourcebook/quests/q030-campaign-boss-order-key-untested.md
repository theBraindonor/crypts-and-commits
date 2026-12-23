---
archived: false
boss: b033-campaign-membership-and-schema-check-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:08:25Z'
history:
- action: promote
  by: John Hoff
  message: null
  'on': '2026-12-23T04:16:24Z'
name: q030-campaign-boss-order-key-untested
origin: mutation-testing wanderer run mutation-testing-20261223T035030Z at 3277d4d
resolution: null
run_commit: 3277d4dd202686abf9aae3682bf4c6b993a85519
run_log: mutation-testing-20261223T035030Z
status: promoted
summary: No test gives a campaign bosses whose order depends on more than small three-digit
  numbers, so the membership order could sort b1000 before b999, put unnumbered bosses
  first, or leave equal numbers unordered without any test failing.
updated_by: John Hoff
updated_on: '2026-12-23T04:16:24Z'
wanderer: mutation-testing
---

# Order of campaign bosses is untested beyond small numbers

Module: `cac.core.campaign_bosses`. Function: `order`, the sort key for every campaign's `bosses` list.

## Mutants

Each changed one behavior. Each survived the module tests (71 passed) and the full suite (2196 passed).

1. Numbers compared as text
   - Original: `int(match[2])`
   - Replacement: `match[2]`
2. Unnumbered names first
   - Original: `else (1, 0, name)`
   - Replacement: `else (-1, 0, name)`
3. No tie-break for equal numbers
   - Original: `return (0, int(match[2]), name)`
   - Replacement: `return (0, int(match[2]))`

## What would break unnoticed

The order decides how a campaign's bosses are stored, returned and written to its log.

1. `b1000-goal` would come before `b999-goal`.
2. Unnumbered legacy bosses would come before the numbered ones.
3. Two bosses with the same number, which can exist until a collision is renumbered, would keep whatever order they arrived in. `coupling.adopt_bosses` sorts a set, so from reading the code that order could differ from one process to the next.

## Why the tests miss it

`test_campaign_bosses.py` uses only `b001-goal` to `b004-goal`, for which all these orders agree. `test_boss_candidates.py` checks a mixed list of names, but for the candidates list, not for campaign membership.

## Check a new test should make

Call `campaign_bosses.validate` with a shuffled list such as `b1000-goal`, `b999-goal`, `b010-z`, `b002-b`, `b002-a`, `legacy`, `Alpha`, and assert that it returns `b002-a`, `b002-b`, `b010-z`, `b999-goal`, `b1000-goal`, `Alpha`, `legacy`. This suggestion comes from reading the code and was not run.
