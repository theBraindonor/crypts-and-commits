---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:56:30Z'
encounter: e003-claude-worktree-guidance
history: []
name: c013-e003-claude-agent-may-bootstrap-fresh-worktree
origin: Developer (Game Master), Claude Code session completing c013/e002
resolution: null
status: recorded
summary: A Claude Code assistant may run cac bootstrap init in a fresh linked Git
  worktree it created in the current session at the developer's request, from that
  worktree's root, after uv sync --locked. Bootstrap stays developer-only in the primary
  checkout, in scratch, test or temporary directories, for a missing or broken .sourcebook,
  and for redeploying edited skill templates.
updated_by: John Hoff
updated_on: '2026-12-20T05:12:56Z'
---

## Decision

Change Claude-side bootstrap permission with a narrow exception: the Claude Code assistant may run `cac bootstrap init` only in a fresh linked Git worktree that it created in the current session at the developer's request. It runs bootstrap from that worktree's root, after `uv sync --locked`. In every other case bootstrap stays developer-only:
- the primary checkout
- scratch, test or temporary directories that are not such a worktree
- repairing a missing or broken `.sourcebook`
- redeploying edited skill templates into this repository

The developer chose this over keeping bootstrap developer-only and over code changes to avoid bootstrap entirely.

## Context

Both worktree spikes, c013/e001 and e002, showed that a fresh worktree needs bootstrap before the client gets CAC over MCP, because `.mcp.json` and `.codex/config.toml` are ignored by Git. In a new worktree, bootstrap only writes those ignored registrations and redeploys framework-owned skill copies. `.sourcebook` and `world.md` are tracked and already present.

## Consequences

e003 updates these to carry the same exception and limits:
- the Claude skill templates
- the phase guides' bootstrap statements, scoped to Claude Code
- the branching guide and migration guide
- the repository CLAUDE.md

Lore workflow-doc-source-of-truth, cli-mcp-parity and skills-authored-only-in-templates still state the blanket prohibition, as does the world summary's Guardrail section. Triage of this ruling on the planning branch should canonize the exception into them. Until then, this ruling is the authority for the exception. Codex permission is decided separately in e004 (see c013-e003-split-worktree-guidance-by-client).
