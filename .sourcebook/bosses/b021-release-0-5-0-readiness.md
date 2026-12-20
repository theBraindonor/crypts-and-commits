---
archived: false
created_by: John Hoff
created_on: '2026-12-20T18:26:26Z'
depends_on: []
name: b021-release-0-5-0-readiness
status: available
summary: 'Release readiness for 0.5.0: the pre-release `uv run nox` run enforces the
  40,000-character phase-guide budget (test fails under a release-gate environment
  variable, warns otherwise), planning-workflow.md (42,351 characters) is brought
  back within it by deliberate restructuring rather than condensing, and stale release
  framing in the migration guide and Quickstart is refreshed (r020). Cutting the release
  stays developer-run.'
updated_by: John Hoff
updated_on: '2026-12-20T18:28:25Z'
---

# b021 Release 0.5.0 readiness

## Goal

Make the project ready to release 0.5.0 (the next release, per ruling c010-e004-next-release-is-0-5-0):

1. **Phase-guide release gate.** The pre-release check enforces the 40,000-character budget on each phase workflow guide (`planning-workflow.md`, `development-workflow.md`). Routine `uv run pytest -q` keeps warning without failing.
2. **Bring the guides within budget.** `planning-workflow.md` is 42,351 characters after c014. Bring it back within budget through deliberate, planned restructuring, not by condensing wording to fit.
3. **Refresh release framing (r020).** The migration guide's "Boss Edition upgrade and workflow adoption" intro still says the package declares 0.2.0 and no release number is selected; `docs/QUICKSTART.md` says "Boss Edition keeps schema 1". Replace the stale version-specific claims with accurate or release-agnostic framing.

## Rationale

Ruling c014-e001-phase-guide-cap-release-gate (canonized into `workflow-doc-source-of-truth`, 2026-12-20) changed the guide limit from a per-change limit to a release gate: work writes complete guidance, and a guide over budget is brought back within it by deliberate planned work before a release. The gate itself was left for planning to design. r020 asked for the migration-guide refresh late in the release process. Both belong to getting 0.5.0 out. (Promoted from r020-refresh-migration-guide-release-framing.)

## Decisions (planning 2026-12-20)

- **Gate location:** the per-guide budget test in `tests/core/test_docs.py` fails instead of warning when a release-gate environment variable is set (for example `CAC_RELEASE_GATE=1`; exact name settled in encounter design), and `noxfile.py` sets it, so the existing pre-release `uv run nox` run enforces the budget. Routine `uv run pytest -q` keeps warning.
- **Budget approach:** settled during encounter design, under the lore's constraints: no condensing to fit and no common-workflow guide extracted merely to save characters. Moving upgrade/maintenance detail into `migration-guide` (which already owns upgrade instructions) is the first option to evaluate.
- **Scope:** readiness only. Bumping the version, the CHANGELOG release entry and tagging 0.5.0 stay a separate developer step.

## Likely touch points

- `noxfile.py`, `tests/core/test_docs.py`.
- `templates/docs/planning-workflow.md` (and `development-workflow.md` if it nears budget), `migration-guide.md`, and their mirrors per `workflow-doc-source-of-truth`.
- `docs/QUICKSTART.md`, CHANGELOG (unreleased notes).

## Success conditions

- `uv run nox` fails when any phase guide exceeds 40,000 characters; routine `uv run pytest -q` only warns.
- Both phase guides are within budget, with guidance still complete and logically consistent (no common-workflow guide extracted merely to save characters).
- The migration guide and Quickstart no longer make incorrect version-specific claims.
- `uv run pytest -q` passes and ruff is clean.

## Open questions

None at goal level; the restructuring approach is an encounter-design choice.
