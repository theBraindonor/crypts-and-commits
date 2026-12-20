---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T05:26:02Z'
encounter: e004-codex-worktree-guidance
history: []
name: c013-e004-codex-agent-may-bootstrap-fresh-worktree
origin: Developer confirmed in the Codex c013/e004 conversation that Codex can use
  the same exception as Claude Code.
resolution: null
status: recorded
summary: Codex may run cac bootstrap init from the root of a fresh linked Git worktree
  it created in the current session at the developer's request, after setting up the
  checkout-local environment. The same exclusions as the Claude Code exception apply.
updated_by: John Hoff
updated_on: '2026-12-20T05:26:02Z'
---

## Decision

Apply the same bootstrap exception to Codex as Claude Code. Codex may run `cac bootstrap init` only from the root of a fresh linked Git worktree it created in the current session at the developer's request, after setting up its environment with `uv sync --locked` in this repository.

## Limits

Bootstrap remains developer-only in the primary checkout, in ordinary scratch, test or temporary directories, for repairing a missing or broken sourcebook, and for deliberately redeploying edited skill templates into an existing checkout. Normal sandbox and client trust requirements apply. As in e003, report the incidental refresh of tracked skill copies during fresh-worktree bootstrap and exclude it from the assistant's intended changes.

## Scope

This decision is for worktree creation and informs the Codex instructions and the affected shared guides in e004. It does not decide the independent review outcome.
