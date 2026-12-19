---
archived: true
boss: b014-git-worktree-support
created_by: John Hoff
created_on: '2026-12-19T20:34:15Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-19: promoted to b014, depending on b010, b012 and b013.'
  'on': '2026-12-19T22:36:46Z'
name: r012-git-worktree-support
origin: Developer (GM), bug-report branch session 2026-12-19
resolution: 'Planning 2026-12-19: promoted to b014, depending on b010, b012 and b013.'
status: promoted
summary: 'Support running crypts-and-commits in git worktrees: documented steps to
  activate CAC in a worktree, so an AI assistant can create a worktree, initialize
  its environment and run the unit tests entirely from within the session.'
updated_by: John Hoff
updated_on: '2026-12-19T22:36:53Z'
---

## Idea

Start experimenting with git worktree support for CAC-driven work.

## Desired end state

From within the AI assistant session, without developer hand-work:

1. Create a git worktree.
2. Initialize its Python environment.
3. Run the unit tests there.

…with the worktree's own crypts-and-commits MCP server/CLI active against that worktree's `.sourcebook`.

## Needed pieces

- Documentation and instructions on how to activate crypts-and-commits in a worktree (likely a packaged doc section, e.g. in the branching guide or migration guide, plus skill guidance where the agent needs it).
- MCP server launched relative to the checkout rather than via an absolute installed-binary path (r011); bootstrap able to target the project's package manager.
- Smoother per-worktree environment setup, which the developer expects from migrating this repo to uv (r010).

## Things planning should consider

- Interaction with "only one open campaign per checkout": worktrees are separate checkouts, so parallel campaigns become possible — workflow guidance may need to say how that fits the branch workflow.
- The search index is derived per checkout; r009 (agents may rebuild the index on branch switch) is related, since a fresh worktree will need an index.
- Whether a worktree needs `cac bootstrap init` (developer-only) or only environment setup, given `.sourcebook`, `.mcp.json` and `.claude/settings.json` are committed.
