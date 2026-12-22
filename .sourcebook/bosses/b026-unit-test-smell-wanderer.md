---
archived: false
campaign: c021-maintenance-and-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T15:50:22Z'
depends_on: []
name: b026-unit-test-smell-wanderer
status: vanquished
summary: 'Define and prove a read-only wanderer that finds unit tests with bad smells
  in the crypts-and-commits region, one test module per run: mocking that replaces
  the behavior under test, and unit tests that drift into integration tests. A finding
  needs a concrete consequence with evidence and becomes a quest; style complaints
  are only logged. CLI, MCP and `integration`-marked tests are not findings by themselves.'
updated_by: John Hoff
updated_on: '2026-12-22T20:31:05Z'
---

# b026 Unit test smell wanderer

## Goal

Define a wanderer that finds unit tests with bad smells, and prove it with a real run from its own worktree. It looks for tests that prioritize coverage over test quality:

- unit tests with overly complex mocking;
- unit tests that act more like integration tests.

## Rationale

Promoted from r025. The mutation-testing wanderer finds behavior the tests do not protect; this one asks whether the existing tests are well built. Its findings are more subjective than a surviving mutant, which also gives b025 a mix of subjective and objective results to observe.

## Scope

- A wanderer definition with its criteria, evidence and outcome, following the decisions below.
- One end-to-end run from its own worktree, following the Wanderer Guide.
- Findings are offered as quests. The wanderer does not change tests.

Out of scope: fixing the smells it reports, and maintaining end-to-end tests (r016).

The archived encounter `review-unit-test-smells` in campaign `v0.1.8-release-readiness` is only partly useful, because it was mostly about slow, duplicated setup. It does show the need for evidence: one of its findings (an over-broad fixture) did not hold up when someone tried to fix it.

## Decisions (planning 2026-12-22)

- **What counts as a finding:** a smell with a concrete consequence, and evidence for it. Style complaints are only logged on the travel. There are two kinds:
  - **Mocking:** the test replaces the behavior it claims to check, or only checks calls to mocks. The quest names a break the test would miss.
  - **Integration drift:** the test depends on modules unrelated to what it checks. The quest names an unrelated change that would break it.
- **Intentional integration tests:** CLI and MCP tests, tests marked `integration`, and ordinary use of temporary files are not findings by themselves.
- **Where it wanders:** the `crypts-and-commits` region only, one test module per run. It only reads tests and never runs or edits them. The developer picks the module for the first run.
- **Order:** before b025.

## Success conditions

- The enabled definition is integrated into the merge target before its worktree is set up.
- A real run publishes one pull request containing only its travel and any quests.
- Each quest names the test, the smell, the evidence for it and its consequence. Finding nothing is a valid outcome.

## Open questions

None at goal level.
