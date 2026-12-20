---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T05:09:55Z'
encounter: e003-claude-worktree-guidance
history: []
name: c013-e003-worktree-creation-steps-only
origin: Developer (Game Master), Claude Code session drafting c013/e003
resolution: null
status: recorded
summary: 'c013''s worktree guidance covers only the steps Claude takes when the developer
  asks it to create a worktree. Work after creation is deferred to the planned wanderer
  goals (b015-b017): long-running wanderer branches cut from main, PRs into main,
  pulls from main, results recorded as rumors, and autonomous low-prompt operation.'
updated_by: John Hoff
updated_on: '2026-12-20T05:09:55Z'
---

## Decision

Restrict e003, and the c013 worktree guidance generally, to what Claude does when the developer asks it to create a worktree:
- create it
- set up its uv environment
- run bootstrap under the worktree exception
- rebuild the index
- start a new session there and verify isolation

Do not add guidance for work after creation.

## Context

The developer's intended use is the planned wanderer feature (b016 record type and skill, b017 mutation-testing wanderer, b015 quests):
- A worktree on a long-running branch cut from main, which the developer creates through a future wanderer skill.
- An agent there runs unit tests, end-to-end tests and similar work without prompting, and doesn't switch branches.
- It records findings as rumors (or later quests), so real code changes still go through the normal campaign process.
- It opens PRs into main and pulls from main as needed.

Low-prompt operation is meant to stay inside the wanderer feature and out of the main change-making workflow.

## Consequences

- e003 doesn't document long-running worktree branches, their PR and pull flow, commit responsibility, or reduced-approval operation; those belong to the wanderer campaigns.
- The existing branching-guide paragraph on independent checkouts (one open campaign per checkout) stands as the statement of how worktrees fit the workflow.
- The bootstrap exception stays narrow: a worktree the agent created at the developer's request. The developer judged re-bootstrap in a long-lived worktree to be rare for CAC consumers and an artifact of developing CAC itself.
