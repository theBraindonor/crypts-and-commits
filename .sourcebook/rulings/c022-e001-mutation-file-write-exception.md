---
archived: false
campaign: c022-coupling-retry-test-gap
created_by: John Hoff
created_on: '2026-12-22T20:45:32Z'
encounter: e001-detect-rewritten-boss-on-retry
history: []
name: c022-e001-mutation-file-write-exception
origin: Developer (John Hoff), approving the opening of c022 and the exception proposed
  with it, 2026-12-22
resolution: null
status: recorded
summary: One-time exception to the `crypts-and-commits` region's rule that `mutant_check.py`
  mutations add no file operations. It covers only q013's change to `coupling`, only
  in c022/e001, on the execution branch and in the scratch copy that checks the archived
  retry, after confirming that every test reaching that code uses a temporary folder.
updated_by: John Hoff
updated_on: '2026-12-22T20:45:32Z'
---

## Decision

The change q013 describes may be applied to `coupling` with `mutant_check.py` in c022/e001, although it writes a file. The exception covers that change only, on the execution branch and in the scratch copy that checks the archived retry. The rule stays as it is for everything else, including wanderer runs.

## Context

The region limits `mutant_check.py` to small logic changes that add no file, network, process or environment operations, because the script is pre-approved and its copy is not a sandbox. b028 requires showing that the edited tests fail when q013's change is applied, and that change rewrites a boss file. The exception in `c021-e004-mutation-file-write-exception` was for that encounter only. The alternative was to rely on c021/e004's results, which came from equivalent edits rather than the final tests.

## Consequences

The write uses existing `cac` functions on the folder each test passes in. Before the change is run, every test that reaches the code is confirmed to use a temporary folder.
