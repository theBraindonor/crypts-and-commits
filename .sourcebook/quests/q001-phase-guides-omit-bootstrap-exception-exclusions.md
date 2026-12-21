---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-21T16:07:06Z'
history: []
name: q001-phase-guides-omit-bootstrap-exception-exclusions
origin: documentation-consistency wanderer run documentation-consistency-20261221T160543Z
  at c775da9 (phase guides vs workflow-doc-source-of-truth lore)
resolution: null
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T160543Z
status: open
summary: planning-workflow.md and development-workflow.md state the agent bootstrap
  exception only as a pointer ("except for the fresh-worktree case in the branching
  guide"), but the workflow-doc-source-of-truth lore requires the phase guides to
  state the exception with its exclusions alongside it. No test pins the exclusions
  in either phase guide, although the wanderer guide, both wanderer templates and
  the branching guide are pinned.
updated_by: John Hoff
updated_on: '2026-12-21T16:07:06Z'
wanderer: documentation-consistency
---

## Inconsistency

The phase guides mention the agent-run `cac bootstrap init` exception only as a cross-reference. The lore that governs these guides requires them to state the exception's exclusions.

## Source locations and conflicting statements

1. **`workflow-doc-source-of-truth` region lore** (crypts-and-commits region): "The phase guides state that bootstrap is developer-run apart from the fresh-linked-worktree exception (the assistant-created worktree described in `cli-mcp-parity` and the Branching Guide), **with its exclusions stated alongside it**, and state that agents run `cac index rebuild`..."
2. **`packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md`**
   - lines 29-30 (Purpose and authority): "Bootstrap is developer-run, except for the fresh-worktree case in the branching guide; ..."
   - lines 565-566 (Orient and synchronize): "Bootstrap is developer-run (worktree exception: branching guide)."
   - lines 741-744 (Developer-only maintenance > Bootstrap): "Only the developer runs it, bar the branching guide's worktree exception; it is never exposed over MCP."
3. **`packages/crypts-and-commits/src/cac/core/templates/docs/development-workflow.md`**
   - lines 28-29 (Purpose and authority) and 588-589 (Orient and synchronize): the same pointer-only wording.

Neither phase guide states the exclusions anywhere: the exception never covers the primary checkout; scratch, test or temporary directories; repairing a missing or broken sourcebook; or redeploying edited skill templates. These exclusions are stated in `wanderer-guide.md` (Set up a wanderer worktree), both `wanderer/SKILL.md` templates, `branching-guide.md` (Create a worktree) and the campaign-manager templates.

## Test coverage gap

`packages/crypts-and-commits/tests/core/test_skills.py::_WORKTREE_BOOTSTRAP_EXCEPTION` (around lines 225-255, used by `test_worktree_bootstrap_exception_is_stated`) pins "scratch, test or temporary directories" for the wanderer guide, both wanderer templates and the branching guide. It has no entry for `planning-workflow.md` or `development-workflow.md`, so the drift is not caught.

## Owning document

Under `workflow-doc-source-of-truth`, the shared bootstrap statement belongs to the phase guides. Planning owns maintenance detail, including the Developer-only maintenance > Bootstrap section. The branching guide owns the worked worktree procedure. Resolve the conflict in one of two ways:
- add the exclusions to the shared phase-guide statement in both guides (the Purpose/Orient copies are synchronized shared text), and extend the test to cover them; or
- if a pointer is the intended design, amend the lore's "with its exclusions stated alongside it" clause in a planning session.
