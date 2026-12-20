---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-19T22:36:16Z'
depends_on:
- b010-agents-rebuild-index
- b012-migrate-workspace-to-uv
- b013-mcp-launch-via-package-manager
name: b014-git-worktree-support
status: vanquished
summary: 'Support running crypts-and-commits in git worktrees: documented steps, and
  skill guidance, so an assistant can create a worktree, initialize its environment,
  have that worktree''s own MCP server/CLI active against its .sourcebook, rebuild
  its index, and run the unit tests, all from within the session.'
updated_by: John Hoff
updated_on: '2026-12-20T05:38:18Z'
---

## Goal

From inside an AI assistant session, with no developer hand-work: create a git worktree, initialize its Python environment, and run the unit tests there, with that worktree's own crypts-and-commits MCP server and CLI active against its own `.sourcebook`. Source: r012.

## Prerequisites

- b012 (uv migration): smoother per-worktree environment setup.
- b013 (MCP launch via package manager): the MCP server resolves relative to the checkout.
- b010 (agents rebuild the index): a fresh worktree needs an index the agent can build itself.

## Success conditions

- A packaged doc section (branching guide or migration guide) explains how to activate CAC in a worktree, and skill guidance covers the steps the agent performs.
- Demonstrated end to end in this repository: create worktree, set up environment, MCP/CLI active, index rebuilt, tests pass.
- Workflow guidance explains how worktrees fit "one open campaign per checkout" (worktrees are separate checkouts, so parallel campaigns become possible) and the branch workflow.
- Tests and ruff clean.

## Open questions

- Does a worktree need `cac bootstrap init` (developer-only), or only environment setup, given `.sourcebook`, `.mcp.json` and `.claude/settings.json` are committed?
- How does the MCP client pick up a worktree's server: a new session started in the worktree, or something more?
