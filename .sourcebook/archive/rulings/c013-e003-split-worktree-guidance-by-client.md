---
archived: true
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:56:25Z'
encounter: e003-claude-worktree-guidance
history:
- action: note
  by: John Hoff
  message: A bounded, campaign-internal sequencing decision. c013/e004 delivered the
    Codex templates, guide subsection and AGENTS.md, closing the intentional mirror
    divergence before integration. Nothing carries forward, so no lore, region or
    world change is needed.
  'on': '2026-12-20T05:44:16Z'
name: c013-e003-split-worktree-guidance-by-client
origin: Developer (Game Master), Claude Code session completing c013/e002
resolution: A bounded, campaign-internal sequencing decision. c013/e004 delivered
  the Codex templates, guide subsection and AGENTS.md, closing the intentional mirror
  divergence before integration. Nothing carries forward, so no lore, region or world
  change is needed.
status: noted
summary: Tactic 4 is split by client. e003, in Claude Code, writes the shared worktree
  procedure in the packaged guides, a Claude Code subsection, the Claude skill templates
  and the Claude bootstrap permission. e004, drafted in Codex, covers the Codex skill
  templates, the Codex guide subsection, AGENTS.md and any Codex bootstrap permission.
  The Codex mirrors diverge on purpose until e004.
updated_by: John Hoff
updated_on: '2026-12-20T05:44:23Z'
---

## Decision

Split campaign tactic 4 (document verified worktree steps) by client:

- e003 (Claude Code) covers:
  - the client-neutral worktree procedure in the shared packaged guides
  - a Claude Code setup subsection
  - the Claude skill templates under `templates/skills/claude/`
  - the Claude-side bootstrap permission
  - the repository CLAUDE.md
- e004 (drafted by the developer in Codex) covers:
  - the Codex skill templates under `templates/skills/codex/`
  - the Codex setup subsection in the guides
  - AGENTS.md
  - any Codex bootstrap permission change

For the shared packaged guides, e003 writes the shared procedure plus the Claude section; e004 adds only the Codex section.

## Context

The two spikes, c013/e001 and e002, showed different client behavior. Claude Code needed no approval prompt and no extra sandbox access. Codex needed hook trust, elevated access and a `safe.directory` override. The developer wants each client's guidance authored from that client.

## Consequences

Between e003 and e004, the Codex skill templates and AGENTS.md keep the blanket bootstrap prohibition, while the Claude templates carry the worktree exception. workflow-doc-source-of-truth normally requires every affected mirror to change in the same change. This ruling makes the gap an intentional, bounded divergence that e004 closes, not a documentation defect.
