---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T19:30:33Z'
depends_on: []
kind: scripted
name: e002-repeated-resolutions-and-demo-ui-entry
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T19:39:13Z'
---

# e002 Check repeated resolutions and correct the demo-ui entry

## Requirements

- Find out, with a full mutant check for each case, whether the tests notice if a resolved record can be given the same resolution again:
  1. dismissing a dismissed rumor;
  2. promoting a promoted rumor;
  3. dismissing a dismissed quest;
  4. promoting a promoted quest;
  5. noting a noted ruling.
- Each case whose mutant survives gets a test that catches it. A case that is already caught gets no new test, and its result is recorded.
- The repository layout section of `CLAUDE.md` describes `packages/demo-ui` as an existing npm package outside the uv workspace, and no longer implies that every package is built with `uv_build`.

This covers r028, r027 and the first two success conditions of b027.

## Rationale

**Repeated resolutions (r028).** The source refuses all five today, because each operation accepts only an `open` record (`recorded` for a ruling). If that guard were loosened, a repeat could overwrite the stored resolution, or the boss a rumor or quest is linked to, and add a second history entry without a reopen. The independent review of c020/e001 noticed the possible gap by reading the core tests. The current tests cover resolving a record a second, different way (`test_dismiss_refuses_promoted_rumors` and its counterparts), but no core test was found for these five. No mutant was run, so the gap is not confirmed.

Canonizing a canonized ruling is left out because `test_dispositions_require_recorded` already covers it.

**Full checks first.** CLI or MCP tests might catch a case that the core tests miss. Only a full check settles that, and it avoids adding tests that protect nothing new.

**demo-ui entry (r027).** `CLAUDE.md` says the package is "Not yet added", but it exists and has its own README and tests. The root `pyproject.toml` lists only `crypts-and-commits` and `demo-api` as workspace members, so the sentence introducing the list is also wrong for `demo-ui`. An assistant reads this file at the start of every session.

## Plan

1. **Run five full mutant checks before changing any test.** Use `uv run python packages/crypts-and-commits/tools/mutant_check.py check MODULE --old=... --new=... --full`, with each check as its own command. The text to replace occurs once in each module.

   | Case | Module | Original | Replacement |
   | --- | --- | --- | --- |
   | 1 | `rumor` | `("open",), "dismissed"` | `("open", "dismissed"), "dismissed"` |
   | 2 | `rumor` | `("open",), "promoted"` | `("open", "promoted"), "promoted"` |
   | 3 | `quest` | `("open",), "dismissed"` | `("open", "dismissed"), "dismissed"` |
   | 4 | `quest` | `("open",), "promoted"` | `("open", "promoted"), "promoted"` |
   | 5 | `ruling` | `("recorded",), "noted"` | `("recorded", "noted"), "noted"` |

   A `broken` or `timeout` result is not an answer: find the cause and run that check again.
2. **Add a test for each survivor** in `tests/core/test_rumor.py`, `test_quest.py` or `test_ruling.py`, beside the existing tests for a second, different resolution. Each test resolves a record, repeats the same operation with a different message, expects the module's error, and asserts that the file's bytes are unchanged. The promotion tests repeat with a second eligible boss, so an overwritten link would show.
3. **Do not change source.** If a new test fails on the unmodified code, that is a real bug: stop and bring it to the developer.
4. **Correct `CLAUDE.md`.** Change only the "Repository layout" section:
   - The introduction becomes: "This is a uv workspace (...) whose members are independent packages, each built with the `uv_build` backend. `packages/demo-ui` is a separate npm package outside that workspace:", keeping the existing link and references in the parentheses.
   - The entry becomes: "`packages/demo-ui` — a demonstration Vite, React and TypeScript chat client for `demo-api`, managed with npm (not a uv workspace member)."
5. **No other documents change.** Tests and `CLAUDE.md` are repository-only, so there is no changelog entry, and no workflow guide, tool reference, skill or CLI/MCP contract is affected. `README.md` already describes `demo-ui` correctly.

## Verification

- Record the full result of all five checks. Every surviving case has a new test.
- For each new test, run its mutant again without `--full`. The result is `killed`, and the new test is among the failing tests.
- The new tests pass on the unmodified source, and `git diff` shows no change under `packages/crypts-and-commits/src`.
- `CLAUDE.md` no longer contains "Not yet added", its new text agrees with the workspace members in the root `pyproject.toml` and with `packages/demo-ui/README.md`, and the diff touches only the "Repository layout" section.
- `uv run pytest -q` passes, `uv run ruff check .` reports no errors and `uv run ruff format --check .` reports no differences.

**Limits.** The checks cover these five guards only. They do not measure how well the three modules are tested overall.

## Log

### Review - 2026-12-22T19:32:10Z - John Hoff

PASS-WITH-NOTES. Independent review found the plan consistent with all five applicable lore items. clean-tests-and-lint is met by the Verification gates. workflow-doc-source-of-truth is met by an explicit and correct reason for no guide changes. cli-mcp-parity, console-best-practices and skills-authored-only-in-templates are not triggered, because only tests and `CLAUDE.md` change. By reading the files, the reviewer confirmed that all five mutation strings occur exactly once, that the three core test files have no test for the five repeats, that canonizing a canonized ruling is already covered, and that the new `CLAUDE.md` text matches the workspace members and the demo-ui README. No mutants or tests were run. Notes for execution: run one full baseline before the five checks, since a "killed" result means nothing if the unchanged suite already fails; and for any case already killed, record the failing tests and confirm they fail because of the repeated resolution. Unverified: whether `AGENTS.md` repeats the stale demo-ui wording, and the coverage claims for r027, r028 and b027. Recommendation: PROCEED, because the plan is narrow, evidence-first and changes no source, and both notes can be followed during execution without redrafting.

### Message - 2026-12-22T19:32:15Z - John Hoff

Responses to the review notes. During execution: (1) run one full baseline before the five checks; (2) for any case that is already killed, record the failing tests and confirm that they fail because of the repeated resolution. If they fail for another reason, treat the case as a gap. Already settled: a text search on 2026-12-22 found no demo-ui or `uv_build` wording in `AGENTS.md`, and no other stale entry in the README files or `docs/`. The encounter's coverage of r027, r028 and b027 was checked against those records when it was drafted.

### Opened - 2026-12-22T19:32:38Z - John Hoff

Developer approved opening after the passing review, 2026-12-22.

### Completed - 2026-12-22T19:39:13Z - John Hoff

Developer confirmed completion, 2026-12-22. All five suspected gaps were real, and each now has a test that catches it. The plan was followed without deviations and no source changed.

Full checks: the unchanged suite passed first (2,143 tests), then all five mutants survived it. After the new tests were added, each mutant was killed in a module check, and the new test was the only one that failed: test_dismiss_refuses_dismissed_rumors, test_promote_refuses_promoted_rumors, test_dismiss_refuses_dismissed_quests, test_promote_refuses_promoted_quests and test_note_refuses_noted_rulings. The unmodified code already refuses all five repeats, so no bug was found. No case was already caught, so the second review note did not apply.

CLAUDE.md now describes demo-ui as an existing npm package outside the uv workspace; only the Repository layout section changed. All 2,181 tests pass, run in eight parallel parts, and ruff is clean. This finishes the three b027 items.
