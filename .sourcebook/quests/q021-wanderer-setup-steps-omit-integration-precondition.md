---
archived: false
boss: b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-22T20:58:33Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: renumbered from q015 after a collision between parallel
    wanderer runs, then promoted to b029.'
  'on': '2026-12-22T21:50:55Z'
name: q021-wanderer-setup-steps-omit-integration-precondition
origin: documentation-consistency wanderer run documentation-consistency-20261222T205650Z
  at e2f3f96
resolution: 'Planning 2026-12-22: renumbered from q015 after a collision between parallel
  wanderer runs, then promoted to b029.'
run_commit: e2f3f96e60f8d39219cb2012cc5f0a477edb514e
run_log: documentation-consistency-20261222T205650Z
status: promoted
summary: The Wanderer Guide says a new wanderer's definition must be integrated into
  the merge target before its worktree is set up, but its own numbered setup steps
  and both wanderer templates never check this. Setup started from a planning or campaign
  checkout can read the record, then cut a worktree that lacks it.
updated_by: John Hoff
updated_on: '2026-12-22T21:50:55Z'
wanderer: documentation-consistency
---

# Wanderer setup steps omit the integration precondition

Paths are under `packages/crypts-and-commits/src/cac/core/templates/`. Line numbers are at e2f3f96.

## Conflicting statements

**The rule** - `docs/wanderer-guide.md` L273-277 ("Where definitions change"): "A run reads its definition from its own checkout, and its worktree is cut from the merge target. So a new wanderer's definition **must be integrated into the merge target before its worktree is set up**, and later changes, enabling and disabling included, reach the wanderer at its next synchronization after integration."

**The setup procedure does not carry it:**

- `docs/wanderer-guide.md` L113-120 ("Set up a wanderer worktree"): step 1 reads the wanderer with `wanderer_get(name)` and checks only whether it is disabled. Step 2 cuts `wanderer-NAME` from the configured merge target.
- `skills/claude/wanderer/SKILL.md` L82-87 and `skills/codex/wanderer/SKILL.md`, steps 1 and 2: the same two steps. Neither template states the precondition anywhere, including in its "Branch and integration" summary.

Step 1 also says a disabled wanderer "can be enabled before or after setup". It does not say there that enabling reaches the worktree only after integration and the next synchronization.

## Failure scenario

This follows from the text; the run did not execute it. Definitions are created on the planning branch or a campaign branch. If the main checkout is still on that branch when the developer asks for setup, `wanderer_get` succeeds. The worktree is then cut from the merge target, which lacks the record. Setup finishes without a warning, and the first run stops because the wanderer is missing.

## Impact

Low to moderate: a wasted setup and a confusing stop. No records are lost, and the worktree recovers at a later synchronization once the definition is integrated.

## Owner

`wanderer-guide.md` owns wanderer setup and the integration model under `workflow-doc-source-of-truth`; both wanderer templates mirror it. A likely fix is a setup check, in all three texts, that the definition exists on the merge target before the worktree is cut.

## Test gap

`tests/core/test_skills.py` pins the "Where definitions change" heading and the shared rule about when definitions change, but no test looks for this precondition in the setup steps.
