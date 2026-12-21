---
archived: false
campaign: c017-documentation-consistency-wanderer
created_by: John Hoff
created_on: '2026-12-21T05:56:30Z'
depends_on: []
kind: scripted
name: e001-define-documentation-consistency-wanderer
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T06:20:27Z'
---

## Requirements

Create and enable the `documentation-consistency` wanderer in the `crypts-and-commits` region. The first run checks shared rules in the packaged planning and development guides, the Wanderer Guide against both wanderer skill templates, and procedural agreement between the Claude and Codex skill templates. Only travel and quest records may persist from a run. The enabled definition must reach `main` before worktree setup and the first run.

## Rationale

b022 needs a small real workload to validate the integrated wanderer workflow. A documentation consistency check can exercise reporting and deduplication while keeping the run's Git changes limited to its own records. Integrating the definition independently lets the wanderer start from the accepted merge target while the campaign work stays on the execution branch.

## Plan

1. Use world-manager to create the `documentation-consistency` record through the CAC MCP server, with `crypts-and-commits` as its only region. Present the exact summary for developer approval before calling `wanderer_create`, then enable it using `wanderer_enable` in the open encounter.
2. Write the five definition sections:
   - **Purpose:** Find contradictory or outdated procedural guidance and report it with evidence.
   - **Process:** Compare shared rules in `packages/crypts-and-commits/src/cac/core/templates/docs/planning-workflow.md` and `development-workflow.md` in the same directory. Compare `wanderer-guide.md` there with both packaged wanderer skill templates under `packages/crypts-and-commits/src/cac/core/templates/skills/`, then check relevant procedural agreement between those Claude and Codex templates. Treat differences specific to the host as legitimate when the workflow semantics agree. Prioritize drift the existing doc and skill tests do not pin.
   - **Changes Allowed:** Read the scoped docs, templates and tests. Persist only the run's travel and any quests through CAC tools. Leave source code, tests, documentation, templates, and the wanderer definition itself free of run edits.
   - **Tools and Techniques Allowed:** Use read-only file and CAC calls for evidence, plus the standard Wanderer Guide operations for logging, quest capture, cleanup and publication. Consult `packages/crypts-and-commits/tests/core/test_docs.py` and `test_skills.py` in the same directory to identify existing coverage.
   - **Outcome:** Follow the Wanderer Guide's archive-inclusive duplicate check. For each distinct new inconsistency, offer one quest with both source locations, the conflicting statements, and the rule's owning document per `workflow-doc-source-of-truth`. Log duplicates and a clean outcome in the travel when applicable.
3. Keep the definition in a commit that contains only the wanderer record, with campaign and encounter changes held on the execution branch. After separate authorization to publish, apply that definition-only commit on an integration branch cut from synchronized `main`, verify the PR includes only the new record, and open the definition PR. Verify acceptance on `main` before handing off to the separately authorized worktree setup and run. Follow the packaged Wanderer Guide and Branching Guide throughout.

## Verification

- Read the record via `wanderer_get` and confirm its identity, enabled flag, sole region, five body sections, scope, and expected quest evidence.
- Verify via Git path/status checks that the proposed integration contains exactly the wanderer record. After merge, verify the accepted merge-target commit includes the definition before setup.
- Before requesting encounter completion, run `uv run pytest -q`, `uv run ruff check .`, and `uv run ruff format --check .` under `clean-tests-and-lint`. Record any known warnings and the verification results in the encounter.
- Leave end-to-end worktree setup, the actual run, and its run PR to later campaign work.

## Log

### Review - 2026-12-21T06:00:20Z - John Hoff

PASS-WITH-NOTES. The plan creates the definition through world-manager in an open encounter, verifies it reaches `main` before setup, and limits run changes to travels and quests. It preserves the documented owners of shared rules and changes no CLI or MCP contracts, console output, skill templates, or workflow guides. The test, lint, and format checks must all pass before the completion request. I recommend proceeding with the wanderer pair as the comparison scope named in the Plan. Coverage of the other Claude and Codex skill pairs remains unverified.

### Message - 2026-12-21T06:00:22Z - John Hoff

Main-thread review disposition: Proceed with the reviewed draft. For the first run, the cross-host template comparison covers the Claude and Codex wanderer templates named in the Plan. The phase guides and Wanderer Guide stay in scope. Handle the verification note during execution: resolve any failing pytest, Ruff lint, or Ruff format check before requesting encounter completion.

### Message - 2026-12-21T06:06:18Z - John Hoff

Created and enabled documentation-consistency in the crypts-and-commits region. Verified the approved summary and five body sections via wanderer_get. Definition-only commit 1da0547 on local branch c017-documentation-consistency-definition adds only the wanderer record against main at f4100a5. Verification: pytest 2,045 passed with two known phase-guide size warnings tracked by b021 (development 41,024 characters and planning 43,924). Ruff lint and format check both passed. Awaiting definition PR publication authorization and integration before completing verification.

### Message - 2026-12-21T06:12:01Z - John Hoff

Verified PR #37 merged into main at c775da9. The PR changed only the documentation-consistency wanderer record. After fetching, verified origin/main contains the merge and the definition matches the approved definition-only branch. The setup prerequisite is met. The encounter awaits developer confirmation to complete.

### Completed - 2026-12-21T06:20:27Z - John Hoff

Developer confirmed completion. Created and enabled the approved documentation-consistency definition, verified its scope and region, and confirmed definition-only PR #37 merged into main at c775da9. Pytest: 2,045 passed with the two known b021 phase-guide size warnings. Ruff lint and formatting checks passed. Worktree setup and the first live run follow in e002.
