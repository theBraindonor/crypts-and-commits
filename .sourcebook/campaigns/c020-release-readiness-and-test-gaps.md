---
archived: false
bosses:
- b021-release-0-5-0-readiness
- b024-record-lifecycle-test-gaps
created_by: John Hoff
created_on: '2026-12-22T15:58:45Z'
name: c020-release-readiness-and-test-gaps
status: draft
updated_by: John Hoff
updated_on: '2026-12-22T15:58:45Z'
---

# c020 Release readiness and record test gaps

## Objective

Complete b021 and b024: make the project ready to release 0.5.0, and close the record lifecycle test gaps found by the first mutation-testing run. The two goals are independent. They share a campaign because both improve what 0.5.0 ships with.

## Tactics

1. **Close the test gaps (b024).** Draft an encounter that adds the tests q004 to q012 describe for `rumor`, finds which equivalent gaps exist in `quest` and `ruling`, and adds those tests. Prove each one by re-running its mutant through `mutant_check.py`, one check per command. Fix source only if a new test exposes a real bug.
2. **Restructure the phase guides (b021, q001).** Draft an encounter that brings `planning-workflow.md` and `development-workflow.md` within 40,000 characters and states the bootstrap exception's exclusions in both, pinned by a test. Decide what moves where during encounter design, before editing.
3. **Add the release gate and refresh the framing (b021, r020).** Draft an encounter, depending on the second, that makes the budget test fail under a release-gate environment variable set by `noxfile.py`, and corrects the stale version claims in the migration guide and Quickstart. It comes after the restructuring so the gate passes when it is added.

The first encounter does not depend on the others and can go first or last.

## Starting points for the restructuring

Measured on 2026-12-22 at cd9c9db: `planning-workflow.md` is 44,041 characters and `development-workflow.md` is 41,115. The exclusions add text to both, so the cuts must be somewhat larger than 4,041 and 1,115.

Candidates to evaluate, not decisions:

- Planning: the Codex patch guard (1,853), Bootstrap (1,502), roadmap adoption (2,037), schema versioning (842) and MCP launcher (901) sections hold maintenance or adoption detail that ordinary planning rarely needs. The migration guide already covers upgrades and roadmap adoption.
- Development: the Quests section (2,555) mirrors planning in full, although campaigns never capture or triage quests.

Constraints from `workflow-doc-source-of-truth`: no condensing of wording to fit, no common-workflow guide extracted merely to save characters, and every moved rule keeps one primary home with its mirrors in step. That lore says planning owns maintenance detail, so moving such detail out needs a developer-approved lore change.

## Settled in encounter design

- Which sections move, where they go, and whether the lore's ownership statement changes.
- The name of the release-gate environment variable.
- How failures are simulated in the new recovery tests, and which `quest` and `ruling` gaps apply.

## Out of scope

- Bumping the version, the CHANGELOG release entry, and tagging or publishing 0.5.0. These stay a separate developer step; unreleased CHANGELOG notes are in scope.
- Test gaps in other modules, a mutation score, and refactoring the code shared by the three record modules.
- The unit test smell wanderer (b026) and observing wanderer runs (b025).
- The `demo-ui` entry in `CLAUDE.md` (r027).

## Success conditions

- Each of the 14 reported mutants, and each equivalent `quest` and `ruling` mutant that applies, is killed through `mutant_check.py`. Those that do not apply are listed with the reason.
- Both phase guides are within 40,000 characters, complete and consistent, and state the bootstrap exclusions, pinned by a test.
- `uv run nox` fails when a phase guide is over budget, while routine `uv run pytest -q` only warns. The full `uv run nox` run passes.
- The migration guide and Quickstart make no incorrect version claims.
- `uv run pytest -q` passes and ruff is clean.
