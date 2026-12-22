---
archived: false
campaign: c022-coupling-retry-test-gap
created_by: John Hoff
created_on: '2026-12-22T20:45:28Z'
depends_on: []
kind: scripted
name: e001-detect-rewritten-boss-on-retry
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T20:54:06Z'
---

# e001 Detect a rewritten boss on an assignment retry

## Requirements

- Repeating an existing boss assignment is documented as read-only. Make two tests in `packages/crypts-and-commits/tests/core/test_coupling.py` fail if a retry ever rewrites the boss, even when only its `updated_by` and `updated_on` stamps change:
  - `test_assignment_defaults_content_and_retry_bytes` (retry on a draft campaign);
  - `test_lifecycle_reactivation_and_archived_retry_preserve_boss_body` (retries on a completed and on an archived campaign).
- Prove it with the change described in quest q013, and prove the archived retry separately.
- Change no source file and no other test.

## Rationale

This is the whole of b028, promoted from q013.

**The gap.** Both tests compare file bytes before and after the retry. The autouse fixture `_default_identity` in `tests/conftest.py` freezes the Git user and the clock, so a retry that restamped the boss would write identical bytes. c021/e004 applied that change, and all 2,148 package tests still passed.

**The fix.** The `identity` fixture in the same file already sets another user and time, and other tests use it this way. Calling it just before each retry makes a restamp visible, and the byte comparison stays as it is. The time must change as well as the user, so that either stamp alone would show.

**Why only two tests.** Together they cover the draft, completed and archived retries. q013 names two more tests with the same weakness, but they check a tiny response budget and a legacy campaign without a status. The source reaches the same retry branch in all of them, so changing those tests too would add no protection. b028 leaves them out.

**Why the archived retry needs its own check.** The lifecycle test contains two retries, and pytest stops at the first failure. With q013's change applied it fails at the completed retry, which says nothing about the archived one. `mutant_check.py` reports only the names of failing tests, not where they failed, so the proof is a contrast between two runs that differ only in the `identity` call before the archived retry. If the lifecycle test fails with that call and passes without it, the archived retry is what catches the change.

**The mutation exception.** The `crypts-and-commits` region limits `mutant_check.py` to changes that add no file operations. q013's change must write a file. The developer granted an exception for this encounter only, recorded in the ruling `c022-e001-mutation-file-write-exception`. The write goes through existing `cac` functions to the folder each test passes in, so it is safe while that folder is temporary. That is checked before anything runs.

## Plan

1. **Edit the two tests.** Add the `identity` fixture to both, and import `UTC` and `datetime`.
   - In the first test, call `identity(user="Jane Doe", when=datetime(2026, 8, 1, tzinfo=UTC))` just before the retry that expects `reused` to be true.
   - In the lifecycle test, make the same call just before the completed retry, and `identity(user="Sam Roe", when=datetime(2026, 9, 1, tzinfo=UTC))` just before the archived retry.
   - Add one short comment in the first test saying why the identity changes. Change no assertion.
2. **Confirm that the write is safe.** List every test in the package that reaches `assign_campaign`, directly or through the CLI or MCP, and confirm that each uses a temporary folder. If one does not, stop and bring it to the developer.
3. **Prove both tests** with `mutant_check.py`, each check as its own command. These checks run only `tests/core/test_coupling.py`, which is enough because no other test changes.
   - `baseline coupling` must report `survived`.
   - **q013's change.** The text to replace is the start of the retry branch's `return _pair_result(` statement in `assign_campaign`, with enough of the following line to be unique. These lines go immediately before it, at the same indentation:

     ```python
     path = boss._load(root, name)[0]
     original = path.read_bytes()
     frontmatter_utils.stamp_updated(goal, root)
     _write_boss(root, path, goal, original)
     ```

     `check coupling` with this change must report `killed`, with exactly the two edited tests failing in that file. The other tests q013 names are expected to pass, because they are unchanged. If any other test fails, explain why before drawing a conclusion.
4. **Prove the archived retry alone.** In the session's scratch folder, copy the parts of the repository the script needs, keeping the layout: the root `pyproject.toml`, and the package's `pyproject.toml`, `README.md`, `src`, `tests` and `tools`. Run the copied script by its path, from this checkout's root and environment. If running it there is not permitted, stop and bring it to the developer.
   - **Archived retry only.** In the copied lifecycle test, remove only the `identity` call before the completed retry. `baseline coupling` must report `survived`. `check coupling` with q013's change must report `killed`, with exactly the two edited tests failing.
   - **Control.** In the same copy, also remove the `identity` call before the archived retry. `check coupling` with q013's change must report `killed`, with only `test_assignment_defaults_content_and_retry_bytes` failing and the lifecycle test passing.

   Nothing from the copy is kept in the repository.
5. **Run the full checks** listed under Verification.

## Verification

- The diff outside `.sourcebook` touches only `test_coupling.py`: the imports, the two fixture parameters, three `identity` calls and one comment. No assertion changes.
- The tests found in step 2 are listed by file, with the conclusion that all use temporary folders.
- Step 3's baseline reports `survived` and its check reports `killed`, with exactly the two edited tests failing in `test_coupling.py`.
- Step 4's baseline reports `survived`. With q013's change, the lifecycle test fails when the archived retry keeps its `identity` call and passes when that call is removed.
- `uv run pytest -q` passes, and `uv run ruff check .` and `uv run ruff format --check .` are clean.

**Limits.** The checks show that these tests catch q013's change. They do not cover every way a retry could write something.

## Log

### Review - 2026-12-22T20:49:00Z - John Hoff

Independent review: PASS-WITH-NOTES, recommend PROCEED. The plan is consistent with all applicable lore. clean-tests-and-lint is met by the full pytest and ruff checks with no weakened assertions. workflow-doc-source-of-truth needs no guide update because only tests change. cli-mcp-parity, console-best-practices and skills-authored-only-in-templates are not engaged. The region's ban on file operations in `mutant_check.py` mutations is covered by the recorded ruling `c022-e001-mutation-file-write-exception`, and the plan stays within its scope and its temporary-folder precondition. Reading the code supports the approach: the frozen identity hides a restamp, the `identity` calls would expose it, the mutation target is unique, and the two scratch runs isolate the archived retry. The reviewer ran no tests or mutations. Notes: include the exact `failing_tests` output from every step 3 and step 4 run in the completion record, and accept that the tiny-budget and legacy-status retry tests keep the same blind spot by design. The c021/e004 result, b028's scope and permission to run the scratch copy were not verified. Rationale for PROCEED: there is no lore conflict, the one rule deviation has a recorded and matching developer exception, and the proof steps can show what they claim. The notes concern completion evidence and an acknowledged scope limit, so the draft does not need to change.

### Message - 2026-12-22T20:49:02Z - John Hoff

Responses to the review notes. (1) The completion record will include the exact failing_tests output from every step 3 and step 4 check. (2) The blind spot left in the tiny-budget and legacy-status tests is accepted: b028 excludes them. (3) If running the copied script from the scratch folder is not permitted, execution stops there and the developer decides. An earlier review of this draft recommended REVISE because the script does not report where a test failed; the contrast between two scratch runs in step 4 was added in response.

### Opened - 2026-12-22T20:49:17Z - John Hoff

Developer approved opening after the passing second review, 2026-12-22.

### Completed - 2026-12-22T20:54:06Z - John Hoff

Developer confirmed completion, 2026-12-22. Both edited tests now fail if a retry rewrites the boss.

Change. Only test_coupling.py: one import line, the identity fixture on two tests, three identity calls and one comment. No assertion or source file changed.

Safe writes. Tests that call assign_campaign are in core (test_boss_record, test_campaign_bosses, test_coupling, test_index_snapshot, test_prime, test_quest, test_rumor), CLI (test_coupling, test_prime) and MCP (test_coupling, test_prime). All use tmp_path, directly or through the autouse fixture that changes into it. test_boss_docs and test_server only mention the tool's name. Confirmed before any mutation ran.

Mutation checks, all on test_coupling.py (56 tests), with failing_tests as reported:
- Final tests, baseline: survived, none.
- Final tests, q013's change: killed; test_assignment_defaults_content_and_retry_bytes and test_lifecycle_reactivation_and_archived_retry_preserve_boss_body.
- Scratch copy without the completed retry's identity call, baseline: survived, none.
- Same copy, q013's change: killed; the same two tests.
- Control, archived retry's identity call also removed, q013's change: killed; only test_assignment_defaults_content_and_retry_bytes.
The last two runs differ only in the archived retry's identity call, so that retry catches the change by itself. The scratch copy's test file also had its line endings changed by the edit for the control, which does not affect the tests.

Full checks. uv run pytest -q: 2,181 passed. ruff check and ruff format --check are clean. No deviations from the plan; running the copied script was permitted.
