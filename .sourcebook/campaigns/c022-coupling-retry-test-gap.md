---
archived: false
bosses:
- b028-coupling-retry-test-gap
created_by: John Hoff
created_on: '2026-12-22T20:43:25Z'
name: c022-coupling-retry-test-gap
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T20:43:25Z'
---

# c022 Coupling retry test gap

## Objective

Complete b028: make the tests fail if repeating an existing boss assignment ever rewrites the boss record. This is a short, tests-only campaign with one planned encounter.

## Tactics

1. **Settle the mutation exception.** Proving the fix means applying q013's change, which writes a file. The `crypts-and-commits` region does not allow that for `mutant_check.py` mutations, and c021/e004's exception was for that encounter only. Ask the developer for a new exception while drafting the encounter, and record the answer as a ruling.
2. **Fix and prove the tests.** Draft one encounter that:
   - sets a different user and a later time through the `identity` fixture before each retry in the two tests b028 names;
   - confirms that the edited tests pass on the current code;
   - applies q013's change with `mutant_check.py`, if the exception is granted, and confirms that both tests fail;
   - checks the archived retry separately, in a scratch copy where the identity changes only before that retry, because pytest stops at the first failure.

c021/e004 already tried this edit in scratch copies, so no surprises are expected.

## Settled in encounter design

- Whether to grant the mutation exception, and exactly which changes it covers. Without it, the encounter can only cite c021/e004's trial, and b028's second success condition would need the developer's decision.
- The exact users and times. Each retry needs its own later time.

## Out of scope

- Source changes; the current code is correct.
- The other two tests q013 names, and r031's archive collision cases, which were dismissed in planning.
- b025's observed runs, and the 0.5.0 release.

## Success conditions

- Both tests pass on the current code.
- With q013's change applied, both tests fail, and the archived retry is shown to catch it separately.
- No source file changes.
- `uv run pytest -q` passes and ruff is clean.
