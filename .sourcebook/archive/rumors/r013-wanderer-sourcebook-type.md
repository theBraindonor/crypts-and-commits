---
archived: true
boss: b016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-19T20:45:07Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b016, depending on b014 (worktrees) and
    b015 (quests).'
  'on': '2026-12-19T22:36:47Z'
name: r013-wanderer-sourcebook-type
origin: Developer (GM), bug-report branch session 2026-12-19, following the worktree-support
  rumors
resolution: 'Planning 2026-12-19: promoted to b016, depending on b014 (worktrees)
  and b015 (quests).'
status: promoted
summary: 'Add a new sourcebook record type, the wanderer: a defined, tightly scoped
  workload that runs with much more autonomy in a git worktree while the main checkout
  works an active campaign, plus skills that drive it end-to-end up to a pushed PR
  of sourcebook changes.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:54Z'
---

## Idea

Introduce a new sourcebook identity: the **wanderer**. It would be defined much like a region, with its own records under a `wanderer` folder in the sourcebook (managed only through MCP/CLI like every other type). A wanderer gives instructions for a workload the assistant can do with much more autonomy than campaign work, inside a git worktree, while the main checkout is busy with an active campaign.

## Intent

- **Tightly scoped:** a wanderer is not allowed to make significant changes. By default it produces findings rather than source-control changes to the code.
- **Findings become quests** (r014), not rumors. In the developer's framing, the GM logs rumors during campaigns, while wanderers offer quests in the wider world.
- **Mostly autonomous:** from the developer telling the assistant to send a wanderer out, through to a pushed PR that carries the resulting sourcebook changes, with no developer steps in between.
- Some wanderers get **limited code-modification rights**, bounded by the wanderer's definition (see r016 for E2E tests).

## Example wanderers

- Mutation testing (r015): finds unit-test gaps and reports them as quests.
- E2E test maintenance (r016): may create and change tests, never the code under test.

## Prerequisite

Worktree support has to work first (r012, which depends on r010 and r011).

## Things planning should consider

- Record shape: name/summary/body instructions, the allowed write scope (none / sourcebook-only / specific paths such as test directories), enabled flag, and perhaps related regions and lore so the applicable lore applies to a wanderer's work.
- Numbered or unnumbered names, plus short references.
- A new skill (e.g. a wanderer skill), in both Claude and Codex template flavors, covering how to set up the worktree, run, record quests, commit, push and open the PR. It also needs guardrails for what autonomy is allowed versus what still needs developer approval. The existing rules are that invoking a skill doesn't authorize pushing or publishing, and that the assistant never runs bootstrap or index rebuild.
- How a wanderer's sourcebook changes are integrated alongside an open campaign on another branch: collision checks, and renumbering on the planning branch.
- How write-scope limits are enforced (lore/skill convention, permissions, or a hook). The developer generally prefers declarative permissions to hooks.
- Packaged docs: planning-workflow, development-workflow, tool-reference, branching-guide; MCP/CLI parity.
