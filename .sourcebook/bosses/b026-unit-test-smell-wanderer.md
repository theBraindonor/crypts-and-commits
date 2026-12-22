---
archived: false
created_by: John Hoff
created_on: '2026-12-22T15:50:22Z'
depends_on: []
name: b026-unit-test-smell-wanderer
status: proposed
summary: 'Define and prove a wanderer that finds unit tests with bad smells: overly
  complex mocking, or unit tests that act like integration tests - tests that put
  coverage ahead of quality. Findings are quests; the wanderer changes no tests. Its
  findings are more subjective than surviving mutants, so the definition needs clear
  criteria and evidence, and must recognize intentional integration tests.'
updated_by: John Hoff
updated_on: '2026-12-22T15:50:22Z'
---

# b026 Unit test smell wanderer

## Goal

Define a wanderer that finds unit tests with bad smells, and prove it with a real run from its own worktree. It looks for tests that prioritize coverage over test quality:

- unit tests with overly complex mocking;
- unit tests that act more like integration tests.

## Rationale

Promoted from r025. The mutation-testing wanderer finds behavior the tests do not protect; this one asks whether the existing tests are well built. Its findings are more subjective than a surviving mutant, which also gives b025 a mix of subjective and objective results to observe.

## Scope

- A wanderer definition with its criteria, evidence and outcome, bounded to the regions it may wander.
- One end-to-end run from its own worktree, following the Wanderer Guide.
- Findings are offered as quests. The wanderer does not change tests.

Out of scope: fixing the smells it reports, and maintaining end-to-end tests (r016).

The archived encounter `review-unit-test-smells` in campaign `v0.1.8-release-readiness` reviewed this repository's unit tests for smells and may be a useful starting point.

## Success conditions

- The enabled definition is integrated into the merge target before its worktree is set up.
- A real run publishes one pull request containing only its travel and any quests.
- Each quest names the test, the smell, the evidence for it and why it matters. Finding nothing is a valid outcome.

## Open questions

- What criteria and evidence make a smell a finding?
- How does it recognize tests that use real files on purpose, such as the CLI and MCP tests?
- Which region or regions may it wander?
