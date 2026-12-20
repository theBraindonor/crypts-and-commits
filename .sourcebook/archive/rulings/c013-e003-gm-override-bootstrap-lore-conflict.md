---
archived: true
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T05:15:01Z'
encounter: e003-claude-worktree-guidance
history:
- action: note
  by: John Hoff
  message: Superseded by the canonization of c013-e003-claude-agent-may-bootstrap-fresh-worktree
    and c013-e004-codex-agent-may-bootstrap-fresh-worktree. The knowingly stale records
    this override accepted (lore cli-mcp-parity, workflow-doc-source-of-truth, skills-authored-only-in-templates
    and the world Guardrail) now state the exception, so the conflict is resolved
    and no further change is needed.
  'on': '2026-12-20T05:44:13Z'
name: c013-e003-gm-override-bootstrap-lore-conflict
origin: Developer (Game Master), Claude Code session reviewing c013/e003
resolution: Superseded by the canonization of c013-e003-claude-agent-may-bootstrap-fresh-worktree
  and c013-e004-codex-agent-may-bootstrap-fresh-worktree. The knowingly stale records
  this override accepted (lore cli-mcp-parity, workflow-doc-source-of-truth, skills-authored-only-in-templates
  and the world Guardrail) now state the exception, so the conflict is resolved and
  no further change is needed.
status: noted
summary: GM override of the REJECT on c013/e003. The developer accepts that e003's
  Claude worktree bootstrap exception conflicts with lore workflow-doc-source-of-truth
  and cli-mcp-parity, which forbid agent-run bootstrap, until ruling c013-e003-claude-agent-may-bootstrap-fresh-worktree
  is canonized in planning triage. Those lore items, skills-authored-only-in-templates
  and the world Guardrail are knowingly stale until then.
updated_by: John Hoff
updated_on: '2026-12-20T05:44:22Z'
---

## Decision

Override the independent reviewer's REJECT of c013/e003-claude-worktree-guidance and move it to reviewed with the plan unchanged.

## Context

The re-review found that e003 conflicts with two applicable, enabled lore items:
- workflow-doc-source-of-truth: "the phase guides retain the prohibition on agent-run bootstrap"
- cli-mcp-parity: "the assistant must never run it, over CLI or MCP ... including scratch and test directories"

e003 adds a Claude Code exception for bootstrap in a fresh worktree to the phase guides, the branching guide, the migration guide, the Claude skill templates and CLAUDE.md. The reviewer held that a recorded ruling doesn't amend lore until it is canonized. It offered two paths: canonize first on the planning branch, or a logged GM override that names the conflicting lore.

## Reason

The exception is the developer's deliberate policy decision, ruling c013-e003-claude-agent-may-bootstrap-fresh-worktree. Updating the lore is already planned through planning-branch triage of that ruling. A planning detour in the middle of the campaign isn't worth it for a change the developer has already decided.

## Consequences

- Until that ruling is canonized, these records knowingly contradict the e003 guides and Claude templates: lore workflow-doc-source-of-truth, cli-mcp-parity and skills-authored-only-in-templates, and the world summary's Guardrail section. Planning triage should canonize the exception into all four.
- The reviewer also flagged a redeploy edge case: bootstrapping a worktree redeploys skill copies from that checkout's templates. The developer accepted the recommended handling, and it is logged on e003 as a plan note.
