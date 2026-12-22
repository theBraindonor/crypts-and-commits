---
archived: false
boss: b026-unit-test-smell-wanderer
created_by: John Hoff
created_on: '2026-12-22T06:50:16Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: promoted to b026, to be done before b025 so that
    the observed runs mix subjective and objective findings.'
  'on': '2026-12-22T15:50:36Z'
name: r025-unit-test-smell-wanderer
origin: Developer (John Hoff), 2026-12-22, while the first mutation-testing wanderer
  run (c019) was in progress
resolution: 'Planning 2026-12-22: promoted to b026, to be done before b025 so that
  the observed runs mix subjective and objective findings.'
status: promoted
summary: 'Add a wanderer that finds unit tests with bad smells: overly complex mocking,
  or unit tests that behave like integration tests. In short, tests that prioritize
  coverage over test quality.'
updated_by: John Hoff
updated_on: '2026-12-22T15:50:36Z'
---

## Rumor

Add another wanderer that focuses on finding unit tests with bad coding smells:

- unit tests with overly complex mocking;
- unit tests that act more like integration tests.

Put another way, it should identify unit tests that prioritize coverage over test quality.

## Notes for triage (added by the assistant, not decisions)

- **Relation to the mutation-testing wanderer (b017):** that one finds behavior the tests do not protect. This one would look at the tests that exist and ask whether they are well built. The two could support each other: a test that covers code but fails to catch a mutation there may be a coverage-only test.
- **Judgment calls:** smells are more subjective than a surviving mutant, so the definition would need clear criteria and evidence for a finding. r023 (improving wanderer finding quality) is related.
- **Intended integration tests:** some tests here use real files on purpose, for example the CLI and MCP tests. The definition would need to separate those from unit tests that have drifted.
- **Earlier work:** the archived encounter `review-unit-test-smells` in campaign `v0.1.8-release-readiness` reviewed this repository's unit tests for smells and may be a useful starting point.
