---
archived: false
boss: null
created_by: John Hoff
created_on: '2026-12-19T20:45:23Z'
history: []
name: r016-e2e-test-maintenance-wanderer
origin: Developer (GM), bug-report branch session 2026-12-19, as an example of a wanderer
  with limited code-write scope (r013)
resolution: null
status: open
summary: 'A wanderer with limited code-modification rights: maintains end-to-end test
  cases (may create and modify tests, never the source under test); more complex because
  true E2E may need a deployed test environment.'
updated_by: John Hoff
updated_on: '2026-12-19T20:45:23Z'
---

## Idea

An E2E-testing wanderer that maintains end-to-end test cases. Unlike the mutation-testing wanderer (r015), it gets **limited** permission to change code: it may create and modify E2E tests, but it may not change the underlying source code. Problems it finds in the product itself become quests (r014).

## Why it's harder

True E2E testing may need a deployed test environment: services, data, credentials, a URL to test against. A wanderer working autonomously in a worktree would have to provision such an environment or be given one. The developer expects this to be more complex than the mutation-testing wanderer.

## Depends on

r012 (worktree support), r013 (wanderer type, including its write-scope model), r014 (quests).

## Things planning should consider

- How the wanderer definition expresses and enforces an allowed write scope limited to test paths.
- Environment options: local stack (e.g. demo-api plus the not-yet-added demo-ui), ephemeral containers, or an existing shared test deployment. Secrets handling.
- Whether the wanderer's test changes go out as a code PR alongside its sourcebook changes, and how that fits an active campaign's branch on the main checkout.
- The demo-api/demo-ui packages could serve as the first target.
