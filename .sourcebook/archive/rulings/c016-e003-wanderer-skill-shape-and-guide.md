---
archived: true
campaign: c016-wanderer-record-type
created_by: John Hoff
created_on: '2026-12-21T03:58:37Z'
encounter: e003-wanderer-skill
history:
- action: note
  by: John Hoff
  message: The packaged wanderer skills already cover worktree setup and runs. The
    registered Wanderer Guide owns that procedure, and existing lore records the skill
    template paths and guide ownership. The order of future workload rollout can be
    decided during backlog triage.
  'on': '2026-12-21T05:28:27Z'
name: c016-e003-wanderer-skill-shape-and-guide
origin: John Hoff (developer), c016/e003 drafting
resolution: The packaged wanderer skills already cover worktree setup and runs. The
  registered Wanderer Guide owns that procedure, and existing lore records the skill
  template paths and guide ownership. The order of future workload rollout can be
  decided during backlog triage.
status: noted
summary: The wanderer skill is a new fourth skill ('wanderer', both flavors) with
  a Set up part (main checkout, creates the long-lived wanderer-<name> worktree) and
  a Run part (session rooted in the worktree). A new registered doc, wanderer-guide,
  owns its procedure; the phase guides get only a pointer.
updated_by: John Hoff
updated_on: '2026-12-21T05:28:29Z'
---

## Decision

1. **Skill shape.** The wanderer skill is a new fourth packaged skill named `wanderer`, in both the Claude and Codex template flavors. It has two parts:
   - **Set up** runs once from the main checkout, at the developer's request. It creates the wanderer's long-lived worktree on branch `wanderer-<name>`, using the Branching Guide's "Create a worktree" procedure and its fresh-worktree bootstrap exception.
   - **Run** happens in a client session rooted in that worktree.
2. **Owning doc.** A new registered doc, `wanderer-guide`, owns wanderer setup, the run procedure and the guardrails. e004 adds the branch and integration model to it. The phase guides carry only a short pointer.

Settled defaults accepted with the decision:
- The branch is named `wanderer-<name>`.
- No example wanderer ships in the templates. b017 is the first real run.

## Context

A session's MCP server writes only to the checkout it started in, so a run must happen in the worktree's own session. campaign-manager is already about 36 KB. Its review and approval gates are deliberately not part of wanderer runs.

development-workflow is already over its 40,000-character budget. The developer decided in e001 that the planning workflow need not cover wanderers.

## Consequences

- `config.SKILL_NAMES` gains `wanderer`.
- `core/docs.py` registers `wanderer-guide`.
- The `skills-authored-only-in-templates` and `workflow-doc-source-of-truth` lore gain the new skill path and doc role, as context edits approved during execution.
