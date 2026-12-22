---
archived: false
campaign: c020-release-readiness-and-test-gaps
created_by: John Hoff
created_on: '2026-12-22T17:29:24Z'
depends_on:
- e002-restructure-phase-guides
kind: scripted
name: e003-release-gate-and-framing
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-22T17:52:37Z'
---

# Encounter

## Requirements

Make the pre-release check enforce the phase-guide budget, and correct the wrong version claims in the shipped guides (boss b021, rumor r020).

Guides are in `packages/crypts-and-commits/src/cac/core/templates/docs/`. `noxfile.py`, `CLAUDE.md` and `docs/` are at the repository root.

### Release gate

- When the environment variable `CAC_RELEASE_GATE` is set to `1`, the budget test in `packages/crypts-and-commits/tests/core/test_docs.py` fails for a phase guide over 40,000 characters. Otherwise it warns, as it does today. The message names the guide, its size and the limit in both cases.
- `noxfile.py` sets the variable for its test sessions, so `uv run nox` enforces the budget under every Python version. Routine `uv run pytest -q` does not set it.

### Version claims in the migration guide

1. **Opening of "Boss Edition upgrade and workflow adoption".** It says the package declares 0.2.0 and that no release number is selected. Releases 0.3.0 and 0.4.0 are tagged since. Rename the section "Library upgrade and workflow adoption" and replace the first paragraph's claims with wording that does not depend on a release: record the actual source version and the target release or verified commit, read the target's guide, and read the version-specific notes for each release crossed. The prerequisites sentence stays.
2. **Notes filed under the wrong release.** The quest, wanderer and travel notes and the note on the fourth skill, `wanderer`, are under "Upgrading from 0.3.0 to 0.4.0". The `v0.4.0` tag has none of them. Move all of them to "Upgrading from 0.4.0 to 0.5.0". The quest note tells the agent to have the developer rebuild the index; under 0.5.0 agents run `cac index rebuild` themselves, so correct that sentence.
3. **Text only this repository's history explains.** "The e014 recording contract", "Pre-e014 libraries", "Within prerelease Boss Edition" and "Actual adoption in this development repository is a subsequent encounter" become plain statements about 0.3.0, or go where they say nothing to a reader.
4. **Release-specific wording for general rules.** "Boss Edition's additive contracts retain schema 1" becomes a statement about every release so far. "May know nothing about Boss Edition" becomes a statement about newer releases.

"Boss Edition (0.3.0)" stays as the name of that release's section.

### Other guides

- `docs/QUICKSTART.md`: "Boss Edition keeps schema 1 and needs no bulk record conversion" becomes a statement that no release so far needs one, pointing at the migration guide for the current schema version. "Agents must not run bootstrap" there is about redeploying hooks; say so, because the fresh-worktree exception exists.
- `branching-guide.md`: its first sentence says it explains Git "with Boss Edition"; it applies to CAC in general.
- `src/cac/core/docs.py`: the migration guide's summary says "Boss Edition workflow adoption"; it becomes "workflow adoption".

### Lore change (needs the developer's approval)

`workflow-doc-source-of-truth` says:

> The budget is a release gate, not a per-change limit: `tests/core/test_docs.py` warns (it does not fail), naming any guide over budget and its size.

Replace that sentence with:

> The budget is a release gate, not a per-change limit: `tests/core/test_docs.py` names any guide over budget and its size, as a warning in routine runs and as a failure when `CAC_RELEASE_GATE=1`, which the pre-release `uv run nox` run sets.

The lore's summary does not change. Approving this encounter for opening approves this exact lore edit.

### Out of scope

The version number, the CHANGELOG release entry, tagging and publishing. Those stay with the developer.

## Rationale

The budget was made a release gate by ruling, but nothing enforces it: an over-budget guide only prints a warning that is easy to miss. `uv run nox` is already the check run before a release, so putting the gate there needs no new command. An environment variable keeps one test for both behaviors, and routine work stays unblocked, which is the point of a release gate.

The version claims mislead the people the migration guide is for. Someone upgrading from 0.4.0 to 0.5.0 would read only the 0.5.0 notes and miss quests, wanderers and travels. Wording that does not name the current release cannot go stale at the next one.

Doing this after the restructuring means the gate passes when it is added.

## Plan

1. Gate: move the budget check in `test_docs.py` into a small helper that takes a guide's name and size, and add tests for its three outcomes: within budget, over budget without the gate (warns), and over budget with it (fails). Set the variable in `noxfile.py` through the session's `env` and mention it in the docstring.
2. Edit the migration guide as listed. Moved notes keep their wording except for the rebuild sentence and joins such as "in the same way". Check every quoted reference to the renamed section.
3. Edit the Quickstart, branching guide and `docs.py` summary.
4. Search the shipped guides, both READMEs, the Quickstart and the skill templates again for release numbers, "Boss Edition" and internal encounter names, and record what remains and why.
5. Add a test that the 0.5.0 section covers quests, wanderers and travels, that the 0.4.0 section does not, and that the opening of the upgrade section names no release number.
6. Update the `uv run nox` line in `CLAUDE.md` and add Unreleased entries to `docs/CHANGELOG.md`.
7. Apply the lore change with `lore_update`, passing the existing summary unchanged.

No skill template, CLI or MCP behavior changes, so no redeployment and no `tool-reference.md` edit is needed. The phase guides do not change.

## Verification

- With a phase guide temporarily padded over the limit, `uv run nox -s tests-3.14` fails on the budget test and names the guide, and the same test run without nox only warns. The padding is then removed and the file checked to be unchanged.
- The full `uv run nox` run passes on Python 3.11, 3.12, 3.13 and 3.14. The four sessions may be run separately, two at a time.
- The version claims listed above are gone, and the final search is recorded.
- Comparing the migration guide with the previous version shows that no upgrade note was lost in the move.
- `uv run pytest -q` passes from the repository root with no new skips, `uv run ruff check .` reports no errors and `uv run ruff format .` leaves no differences.

Risk: this may be the first full `uv run nox` run since the uv migration and the newest tests, so it could show failures on older Python versions that this encounter did not cause. If so, record them here and ask the developer whether to fix them in this encounter.

## Log

### Review - 2026-12-22T17:31:28Z - John Hoff

Independent review: PASS-WITH-NOTES, recommended action PROCEED. The plan is consistent with all five applicable lore items: tests and lint are gated without skips, no CLI/MCP contract or skill template changes, the migration guide is the right owner for the upgrade notes, and the `workflow-doc-source-of-truth` edit is quoted exactly and tied to developer approval. The version claims were checked against the `v0.4.0` tag: quests, wanderers, travels and the wanderer skill are absent from it, and the notes staying under 0.4.0 belong there. Both phase guides are under 40,000 characters as the test measures them, so the gate should pass when added. Notes for execution: (1) change "only from this release on" in "Adopt an existing roadmap" to name 0.4.0; (2) reconcile the 0.4.0 ruling note's "tell the developer, who runs `cac index rebuild`" with the 0.5.0 rule; (3) make the helper tests set and unset `CAC_RELEASE_GATE` explicitly, because nox sets it; (4) update the budget comment in `test_docs.py`; (5) fix cross-references in moved notes, and match full release numbers so "Python >=3.11" does not trip the new test; (6) compare the lore body before and after the edit. Not verified: nox results on older Python versions, and scope against r020, b021 and the budget ruling. Proceeding is recommended because the notes are small and fit the encounter's existing intent and files.

### Message - 2026-12-22T17:31:31Z - John Hoff

Responses to the review's notes, all to handle during execution:

1. "Only from this release on" in "Adopt an existing roadmap" names 0.4.0.
2. The 0.4.0 ruling note keeps what was true for that release and adds that from 0.5.0 agents run the rebuild themselves.
3. The helper tests set and unset `CAC_RELEASE_GATE` with `monkeypatch`, so they give the same result under nox and in routine runs.
4. The comment above `PHASE_GUIDE_CHARACTER_CAP` describes both modes.
5. Moved notes stop referring to the ruling note they followed, and the new test matches full release numbers.
6. Compare the lore body before and after the edit.

Unverified items: the list of skills to discover after redeployment gains `wanderer`, which bootstrap deploys. The nox result is part of Verification. Scope was drafted from b021 and r020 and covers both.

### Opened - 2026-12-22T17:31:57Z - John Hoff

Developer approved opening, including the exact workflow-doc-source-of-truth replacement sentence.

### Message - 2026-12-22T17:39:47Z - John Hoff

Execution and verification results. All Requirements are met.

**Release gate.** `check_phase_guide_budget` in `test_docs.py` warns in routine runs and fails when `CAC_RELEASE_GATE=1`, which `noxfile.py` sets. Four new test cases cover its outcomes and set or unset the variable themselves. With a planning guide padded to 41,322 characters, `nox -s tests-3.14` failed on exactly the budget test (1 failed, 2,122 passed) and named the guide; the same test without the variable gave only the warning.

**nox.** All four sessions pass: Python 3.11, 3.12, 3.13 and 3.14, 2,123 tests each. The risk of older-version failures did not come up.

**Version claims.** All listed claims are corrected. The quest, wanderer, travel and fourth-skill notes are under 0.5.0. Facts now stated were checked against the tags: roadmap recording is in v0.3.0, and the persistent `reactivated` flag is not in v0.3.0's campaign frontmatter handling as the 0.4.0 notes describe. A sentence-by-sentence comparison shows that only the sentences meant to change did, so no upgrade note was lost.

**Final search.** What remains is legitimate: release headings and references to them, facts about a named release ("added in 0.3.0", "only from 0.4.0 on"), the "Boss Edition (0.3.0)" section name, record-name examples such as `c012-e003-cache-keys` and `e000`, and the README's account of this repository's first campaign.

**Review notes.** All six are done, and the list of skills to discover after redeployment includes `wanderer`. Comparing the lore before and after shows that only the approved sentence and the audit stamp changed.

**Deviations.** The guide was padded in a disposable copy of the repository, not in the checkout, so the checkout was never altered. The four nox sessions ran at the same time, not two at a time.

**Gates.** 2,156 tests pass with no skips or warnings (five new cases), run as ten parallel parts covering every collected test. `uv run ruff check .` is clean and `uv run ruff format` leaves no differences. The phase guides, skill templates and Tool Reference are unchanged, so nothing needs redeploying.

### Completed - 2026-12-22T17:52:37Z - John Hoff

Developer confirmed completion. The release gate fails under nox and warns in routine runs, nox passes on Python 3.11 to 3.14, and the version claims are corrected.
