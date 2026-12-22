---
archived: true
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T20:17:16Z'
encounter: e004-verify-first-smell-run
history:
- action: note
  by: John Hoff
  message: No world update needed. This was a one-time exception for two mutations
    in c021/e004 and has been used. The crypts-and-commits region's rule against mutations
    that add file operations stays as written; any later need requires a new decision.
  'on': '2026-12-22T20:35:47Z'
name: c021-e004-mutation-file-write-exception
origin: Developer (John Hoff), response to the first independent review of c021/e004,
  2026-12-22
resolution: No world update needed. This was a one-time exception for two mutations
  in c021/e004 and has been used. The crypts-and-commits region's rule against mutations
  that add file operations stays as written; any later need requires a new decision.
status: noted
summary: One-time exception to the `crypts-and-commits` region's rule that `mutant_check.py`
  mutations add no file operations. It covers only q013's change and its control in
  c021/e004, which rewrite a boss file through existing `cac` functions, after confirming
  that every test reaching that code uses a temporary folder.
updated_by: John Hoff
updated_on: '2026-12-22T20:36:02Z'
---

## Decision

Two mutations in c021/e004 may write a file: the change q013 describes, and the control at the same place. The exception covers these two mutations of `coupling`, on the full suite and in the trial of q013's suggested test. The rule stays as it is for everything else, including wanderer runs.

## Context

The region limits `mutant_check.py` to small logic changes that add no file, network, process or environment operations, because the script is pre-approved and its copy is not a sandbox. q013's finding is about a file being rewritten, so it cannot be tested without a write. The alternatives were running the same change without the script, which carries the same risk, and accepting q013 from reading alone.

## Consequences

The write uses existing `cac` functions on the folder each test passes in. Before either mutation runs, every test that reaches the code is confirmed to use a temporary folder.
