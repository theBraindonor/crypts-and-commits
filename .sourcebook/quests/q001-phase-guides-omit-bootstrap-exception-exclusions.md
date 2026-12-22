---
archived: false
boss: b021-release-0-5-0-readiness
created_by: John Hoff
created_on: '2026-12-21T18:20:58Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-21: promoted to b021, which restructures the same phase
    guides. The exclusions will be stated in both guides and pinned by a test.'
  'on': '2026-12-21T23:55:37Z'
name: q001-phase-guides-omit-bootstrap-exception-exclusions
origin: documentation-consistency wanderer run documentation-consistency-20261221T181929Z
  at c775da9
resolution: 'Planning 2026-12-21: promoted to b021, which restructures the same phase
  guides. The exclusions will be stated in both guides and pinned by a test.'
run_commit: c775da9d39bd87f7aeb77bb6316244cef324b588
run_log: documentation-consistency-20261221T181929Z
status: promoted
summary: Both phase guides state the fresh-worktree bootstrap exception only as a
  pointer to the branching guide, without the exclusions (primary checkout; scratch,
  test or temporary dirs; sourcebook repair; template redeployment) that workflow-doc-source-of-truth
  requires stated alongside it. No test pins them.
updated_by: John Hoff
updated_on: '2026-12-21T23:55:37Z'
wanderer: documentation-consistency
---

# Phase guides omit the bootstrap exception's exclusions

## Conflicting statements

**Rule (region lore `workflow-doc-source-of-truth`):** "The phase guides state that bootstrap is developer-run apart from the fresh-linked-worktree exception (the assistant-created worktree described in `cli-mcp-parity` and the Branching Guide), **with its exclusions stated alongside it**, and state that agents run `cac index rebuild` (CLI only) after a branch switch or a stale/missing index report."

**Phase guides** (`packages/crypts-and-commits/src/cac/core/templates/docs/`):

- `planning-workflow.md` ~L29-30 and `development-workflow.md` ~L28-29 (Purpose and authority): "Bootstrap is developer-run, except for the fresh-worktree case in the branching guide; agents run `cac index rebuild` ..."
- `planning-workflow.md` ~L565-566 and `development-workflow.md` ~L588-589 (Orient and synchronize): "Bootstrap is developer-run (worktree exception: branching guide)."
- `planning-workflow.md` ~L741-743 (Developer-only maintenance > Bootstrap): "Only the developer runs it, bar the branching guide's worktree exception; it is never exposed over MCP."

None states the exclusions. They appear only in `branching-guide.md` ~L285-291 ("The developer runs bootstrap in all other cases, including the primary checkout, ordinary scratch, test or temporary directories, repair of a missing or broken `.sourcebook`, and deliberate redeployment of edited skill templates into an existing checkout"), and in `wanderer-guide.md` L101-107 and both wanderer and campaign-manager skill templates.

## Owner

`planning-workflow.md` is primary (planning owns maintenance detail, and the Bootstrap section lives there); `development-workflow.md` carries the mirror. Alternatively, if pointer-only phrasing is intended (both phase guides are over the 40,000-character budget), the lore's "with its exclusions stated alongside it" clause is the statement to correct, in a developer-approved lore change.

## Test gap

`tests/core/test_skills.py::_WORKTREE_BOOTSTRAP_EXCEPTION` pins "scratch, test or temporary directories" for the wanderer guide, branching guide and skill templates, but has no entry for `planning-workflow.md` or `development-workflow.md`, so this divergence is not caught.
