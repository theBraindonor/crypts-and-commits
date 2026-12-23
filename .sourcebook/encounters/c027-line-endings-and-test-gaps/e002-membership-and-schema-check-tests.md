---
archived: false
campaign: c027-line-endings-and-test-gaps
created_by: John Hoff
created_on: '2026-12-23T04:39:11Z'
depends_on: []
kind: scripted
name: e002-membership-and-schema-check-tests
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T04:51:58Z'
---

# e002 Membership and schema check tests

Paths starting with `src/` or `tests/` are under `packages/crypts-and-commits/`.

## Requirements

1. A test fails if the order of campaign bosses compares numbers as text, puts unnumbered names first, or leaves bosses with the same number in the order they arrived (q030).
2. A test fails if reading a campaign returns its stored `bosses` list out of order, or if selecting the same bosses again then changes a file (q031).
3. A test fails if a campaign is accepted with a `bosses` value that is not a list, an invalid boss name, both `boss` and `bosses` present with one of them empty, or an empty legacy `boss` (q032).
4. A test fails if the schema version check restamps and rewrites the world file (q033).
5. The new and changed tests pass against the unmodified code. No file under `src/` changes.

Out of scope: further gaps in these modules, and merging or removing the overlapping world tests from q034.

## Rationale

Completes b033. Wanderers showed that the first three kinds of breakage survive the whole suite, and argued from the code that the fourth would too. The first three protect the rules that decide which bosses a campaign owns. The fourth protects the documented promise that bootstrap only reports a schema difference.

Design choices:

- **The expected results were tried first.** During drafting, the checks for q030, q031 and q032 were run against the current code in temporary sourcebooks. Every expected order, refusal and unchanged file was as the quests describe, so no product bug is expected.
- **Extend the existing tests where they already make the right assertions.** `test_malformed_storage_rejected_without_repair` checks that reading and opening both fail and that no file changes, so q032 only needs more cases. `test_check_schema_version_never_writes` compares the right file, but under the same frozen clock and user that wrote it. It only needs a different identity.
- **Compare bytes in the schema check test.** This also catches a changed line ending.
- **Run every mutation before and after.** The first run confirms that the gap still exists, and is the first real run of q033's claim. The second shows that the new tests close it.

## Plan

1. **Before changing any test**, run the nine mutations listed under Verification against their modules, and record the results. All nine are expected to survive. If one is already killed, record which test catches it and continue.
2. **`tests/core/test_campaign_bosses.py`:**
   - Add a test that calls `campaign_bosses.validate` with `b1000-goal`, `b999-goal`, `b010-z`, `b002-b`, `b002-a`, `legacy` and `Alpha`, and expects `b002-a`, `b002-b`, `b010-z`, `b999-goal`, `b1000-goal`, `Alpha`, `legacy`. The input has `b002-b` before `b002-a`, so a missing tie-break is visible.
   - Add a test that creates a draft campaign with `b001-goal` and `b002-goal` and rewrites its stored `bosses` as `b002-goal`, `b001-goal`. `campaign.read_campaign` returns them in order, and `campaign.set_bosses` with the same two bosses leaves every file unchanged.
   - Add these cases to `test_malformed_storage_rejected_without_repair`:
     - `{"bosses": "goal"}` and `{"bosses": {"b001-goal": None}}`
     - `{"bosses": ["../bad"]}`
     - `{"boss": "b001-goal", "bosses": []}` and `{"boss": None, "bosses": ["b001-goal"]}`
     - `{"boss": ""}`
3. **`tests/core/test_world.py`:** in `test_check_schema_version_never_writes`, use the `identity` fixture after creating the world to set a different user and a later time. Compare the file's bytes before and after the check.
4. If a new or changed test fails against the unmodified code, stop and decide with the developer. Do not adjust the test to pass.

No guide, tool reference, skill template or changelog changes: only tests change, so no documented behavior does.

## Verification

- `uv run pytest -q` passes, run in parallel parts whose counts add up to the collected total. `uv run ruff check .` reports nothing and `uv run ruff format .` changes nothing.
- After the test changes, `mutant_check.py check` reports `killed` for each of these nine mutations, and the failing tests are the intended ones:
  - `campaign_bosses`, q030:
    1. `int(match[2])` becomes `match[2]`
    2. `else (1, 0, name)` becomes `else (-1, 0, name)`
    3. `return (0, int(match[2]), name)` becomes `return (0, int(match[2]))`
  - `campaign_bosses`, q031:
    4. `return validate(metadata["bosses"])` becomes `return validate(metadata["bosses"]) and metadata["bosses"]`
  - `campaign_bosses`, q032:
    5. `if not isinstance(names, list):` becomes `if names is None:`
    6. `boss.validate_name(name)` becomes `isinstance(name, str) or boss.validate_name(name)`
    7. `if "boss" in metadata and "bosses" in metadata:` becomes `if metadata.get("boss") and metadata.get("bosses"):`
    8. `[] if scalar is None else [scalar]` becomes `[] if not scalar else [scalar]`
  - `world`, q033:
    9. `stored = int(post.get(SCHEMA_VERSION_KEY, 1))` becomes `stored = int(post.get(SCHEMA_VERSION_KEY, 1)); frontmatter_utils.stamp_updated(post, root); write_post(root, _existing_world_path(root), post)`
- Mutation 9 makes an unwanted write happen, which is the finding it tests, so it uses the `crypts-and-commits` region's exception. It writes only through the existing `write_post`, in the folder the test passes in. Run it at module scope only, never with `--full`. Before running it, confirm that every test in `tests/core/test_world.py` that calls `check_schema_version` passes `tmp_path`. A search during drafting found six calls, all with `tmp_path`.
- `git diff` shows no change under `src/` from this encounter. The branch already contains e001's uncommitted source changes, so compare with a copy of `git diff -- packages/crypts-and-commits/src` taken before starting.

Limits: the checks run on Windows only.

## Log

### Review - 2026-12-23T04:42:27Z - John Hoff

PASS-WITH-NOTES. Independent review by reading only; no tests or mutations were run. The plan is consistent with all five applicable lore items: clean-tests-and-lint is honored, workflow-doc-source-of-truth is met by an explicit reason for no documentation change, and cli-mcp-parity, console-best-practices and skills-authored-only-in-templates are not triggered by a tests-only change. The nine mutations are named exactly, each target text occurs once, and by reading, the planned tests should kill each one. Mutation 9 meets the region's unwanted-write exception: it writes only through `write_post` on the test's own root, runs at module scope, and all six `check_schema_version` calls in `test_world.py` use `tmp_path`. Notes: (1) put the q031 "same selection changes no file" check in its own test, because mutation 4 would otherwise stop at the read-order assertion; (2) run an unchanged `baseline` for `campaign_bosses` and `world` before each mutation round; (3) record that "unmodified code" means the working tree with e001's uncommitted source changes; (4) if the suite runs in parts, take the collected total after the new tests are added. Not verified: the contents of q030-q034, b033 and e001, and the reported drafting trials. Recommendation: PROCEED, because the notes affect the strength of the evidence and not the scope or lore compliance.

### Message - 2026-12-23T04:42:29Z - John Hoff

Proposed responses to the review's notes, to carry out during execution in addition to the Plan:

1. Split the q031 check into two tests, one for the order returned by `read_campaign` and one for `set_bosses` leaving every file unchanged. Mutation 4 must make both fail.
2. Run `mutant_check.py baseline` for `campaign_bosses` and `world` before each round of mutations. Both must report `survived`.
3. "The unmodified code" means the working tree, which includes the source changes from the completed e001.
4. Take the collected total after the new tests are added.

e002 has no dependency on e001: it tests different behavior, and e001 is already completed.

### Opened - 2026-12-23T04:44:01Z - John Hoff

Developer approved opening on 2026-12-22.

### Message - 2026-12-23T04:46:56Z - John Hoff

Verification results (2026-12-22, Windows). "Unmodified code" is the working tree with e001's source changes.

- **Before any test change:** both baselines passed (71 tests in `campaign_bosses`, 45 in `world`) and all nine mutations survived. This was the first real run of q033's claim, and it held.
- **After:** both baselines passed (80 and 45), and all nine mutations were killed by the intended tests:
  - 1-3 by the new order test;
  - 4 by both new out-of-order storage tests;
  - 5-8 by the new malformed storage cases;
  - 9 by `test_check_schema_version_never_writes`.
- Every new and changed test passes against the unmodified code, so no product bug was found.
- All 2,279 tests pass, run in eight parallel parts whose counts add up to the collected total, taken after the tests were added. `ruff check .` reports nothing and `ruff format .` changes nothing.
- The diff under `src/` is identical to the copy taken before starting.

The q031 check was split into two tests, as proposed after the review.

### Completed - 2026-12-23T04:51:58Z - John Hoff

Developer confirmed completion on 2026-12-22 after reviewing the verification results.
