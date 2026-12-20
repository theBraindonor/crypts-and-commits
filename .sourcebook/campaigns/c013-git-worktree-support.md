---
archived: false
bosses:
- b014-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T04:26:07Z'
name: c013-git-worktree-support
status: draft
updated_by: John Hoff
updated_on: '2026-12-20T04:26:07Z'
---

# Git worktree support

## Goal

Verify CAC worktree setup end to end in Codex and Claude Code, then document the steps that worked.

## Tactics

1. Run one spike in Codex and one in Claude Code. Give each client a real worktree on its own throwaway branch. Record the commands, prerequisites, and any manual steps needed to make each worktree usable.
2. In each worktree, create its own Python environment with uv and verify that CAC's CLI and the client's CAC MCP server operate against that checkout. If provisioning requires `cac bootstrap init`, the developer runs it in that worktree under the current repository instructions. Rebuild the CAC index and verify its status. Verify that `uv run pytest -q` and `uv run ruff check .` pass from that worktree.
3. In each spike, verify the repository's separate CodeGraph initialization and how the client finds the worktree's index. Keep CodeGraph guidance in this repository's AGENTS.md and CLAUDE.md.
4. After both spikes verify the procedure, update the packaged CAC guides and skill templates with the verified worktree steps, including client setup, when bootstrap is needed, one open campaign per checkout, and how worktrees fit the branch workflow. Discuss any change to bootstrap permissions with the developer based on the results.

## Completion evidence

Capture both worktree runs, including checkout identity, environment paths, CAC MCP and CLI checks, index status, and test and lint results. Verify the documentation and skill changes against those runs.
