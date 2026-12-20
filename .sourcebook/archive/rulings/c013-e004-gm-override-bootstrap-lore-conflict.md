---
archived: true
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T05:28:27Z'
encounter: e004-codex-worktree-guidance
history:
- action: note
  by: John Hoff
  message: Superseded by the canonization of c013-e004-codex-agent-may-bootstrap-fresh-worktree
    and c013-e003-claude-agent-may-bootstrap-fresh-worktree. Lore cli-mcp-parity,
    workflow-doc-source-of-truth, skills-authored-only-in-templates and the world
    Guardrail now state the exception, so the conflict this override accepted is resolved
    and no further change is needed.
  'on': '2026-12-20T05:44:14Z'
name: c013-e004-gm-override-bootstrap-lore-conflict
origin: Developer explicitly directed that c013/e004 follow the e003 path and override
  the independent REJECT, in response to the proposed reason of deliberate policy
  and later planning triage.
resolution: Superseded by the canonization of c013-e004-codex-agent-may-bootstrap-fresh-worktree
  and c013-e003-claude-agent-may-bootstrap-fresh-worktree. Lore cli-mcp-parity, workflow-doc-source-of-truth,
  skills-authored-only-in-templates and the world Guardrail now state the exception,
  so the conflict this override accepted is resolved and no further change is needed.
status: noted
summary: GM override of the REJECT for c013/e004. The deliberate Codex fresh-worktree
  bootstrap exception may proceed through review despite the current cli-mcp-parity
  and workflow-doc-source-of-truth prohibitions. Reconcile the conflicting lore during
  planning triage.
updated_by: John Hoff
updated_on: '2026-12-20T05:44:25Z'
---

## Decision

Override the independent reviewer's REJECT for `c013/e004` and move the unchanged plan to reviewed, following the same review path used for `c013/e003`.

## Reason

The Codex fresh-worktree bootstrap exception is the developer's deliberate policy decision, recorded in `c013-e004-codex-agent-may-bootstrap-fresh-worktree`. As with e003, defer reconciling the enabled `cli-mcp-parity` and `workflow-doc-source-of-truth` lore to planning triage. Triage should also reconcile the broader bootstrap wording in `skills-authored-only-in-templates` and the world Guardrail. The standard opening approval still applies.
