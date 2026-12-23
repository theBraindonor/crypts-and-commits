---
archived: false
campaign: c028-release-0-5-0
created_by: John Hoff
created_on: '2026-12-23T05:09:58Z'
depends_on: []
kind: scripted
name: e001-release-documentation
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T05:20:01Z'
---

# e001 Release documentation

## Requirements

Bring the documents that ship outside the MCP server up to date with everything since 0.4.0.

1. **`README.md`**
   - Explain quests, wanderers and travels in the domain model, and correct the count "seven object types", which already precedes a list of eight.
   - Mention quests and wanderers in the opening description of `.sourcebook/`, the agent skills section, short references (`qNNN`), "How work flows" and the exploration commands.
   - Link the Wanderer Guide in the documentation list.
   - Replace the c001 worked example, which describes records as open that are now completed and archived.
2. **`docs/QUICKSTART.md`**
   - Add a section on wanderers: defining and enabling one, integrating it into the merge target, asking the assistant to set it up and run it, merging its pull request with a merge commit, and triaging its quests.
   - Add `rNNN` and `qNNN` to the short references section.
   - Mention the fresh worktree exception where the guide says bootstrap is never run by an agent.
3. **`packages/crypts-and-commits/README.md`**, the PyPI page: four deployed skills instead of three, quests, wanderers and travels, `qNNN`, the Wanderer Guide, and the recommended uv install.
4. **`docs/CHANGELOG.md`**, unreleased section
   - Write a new introduction for the release titled "Wandering Around with Crypts and Commits". The current one covers only the move to uv and the launcher.
   - Add the missing entries for quest records (c014) and Git worktree support (c013).
   - Correct the statement that `cac bootstrap init` stays developer-only, which omits the fresh worktree exception.
   - Check the section against every campaign from c010 to c027 and add anything else users would notice.
5. **`CLAUDE.md`, `AGENTS.md`, `packages/demo-api/README.md` and `packages/demo-ui/README.md`**: review, and fix only what is stale.

The changelog keeps its `[Unreleased]` heading here. e002 sets the version, date and title.

## Rationale

0.5.0 is the first release with quests, wanderers and travels, but a new reader of the README, the Quickstart or the PyPI page would not learn what they are. The changelog is also the text of the GitHub release, and it leaves out two campaigns. The packaged guides already cover all of this, so these documents should introduce the features and point to the guides, not repeat their procedure.

## Plan

1. List what changed for users since `v0.4.0`, from the postmortems of c010 to c027 and the commit history, and compare it with the changelog. Use the migration guide's "Upgrading from 0.4.0 to 0.5.0" as a second source.
2. Update the changelog.
3. Update `README.md`. Base the new worked example on c027: two goals, the wanderer quests behind one of them, and the travel of a run that found them. These records are completed and archived, so the example stays true. Its commands must include archived records where a list is used.
4. Update `docs/QUICKSTART.md`. Keep the wanderer section short: what a wanderer is, the commands to define and enable one, the two requests the developer makes ("Set up wanderer NAME", "Run wanderer NAME"), and the merge commit rule. Leave the run procedure, stop conditions and authorization to the Wanderer Guide.
5. Update the package README. It uses absolute GitHub links, because it is shown on PyPI.
6. Review the four remaining documents against the code and fix stale statements.
7. Check every claim added or changed against the code, the packaged guides or the command's `--help`.

No file under `templates/`, `core/`, `cli/` or `mcp/` is expected to change, so no owning guide or mirror needs an update. If the review finds a defect in a packaged guide, record it and ask the developer before changing it.

## Verification

- Run every read-only command shown in the README's exploration section and worked example, and confirm the output matches the text.
- Confirm that every other `cac` command and option added or changed in the documents exists, using `--help`.
- Confirm that every relative link in the changed documents points to an existing file, and every GitHub link in the package README to a path in this repository.
- Search the documents for the stale statements listed above and confirm that none remain.
- `uv run pytest -q` passes, `uv run ruff check .` reports no errors and `uv run ruff format --check .` reports no changes.

Limit: these checks show that the documents are accurate, not that they are clear. The developer's reading of the README and Quickstart covers that.

## Log

### Review - 2026-12-23T05:13:14Z - John Hoff

PASS-WITH-NOTES, recommended action PROCEED. Independent review checked the plan against all five applicable lore items. clean-tests-and-lint, workflow-doc-source-of-truth and skills-authored-only-in-templates are honored; cli-mcp-parity is honored with one gap; console-best-practices does not apply. The stale statements spot-checked in the README, changelog and PyPI page are real, and c027 is a sound basis for the worked example. Notes for execution: (1) the PyPI README also says agents never run bootstrap, which omits the fresh worktree exception and is not in the requirements list; (2) b033's quests came from two travels, mutation-testing (q030-q032) and unit-test-smells (q033), so the example must not credit one run with all four; (3) the Quickstart wanderer section should say that a run needs a new session rooted in the wanderer's worktree, and that definitions change through world-manager in a planning session or campaign encounter; (4) other README lists of record types and world-planner's triage scope are also incomplete; (5) exploration commands need --include-archived where the live list is empty. Unverified: whether the demo packages have regions with their own lore, and the campaign-by-campaign changelog comparison, whose coverage should be stated at completion. Recommended to proceed because the plan is specific, conflicts with no lore, and every note fits its stated aim of bringing these documents up to date.

### Message - 2026-12-23T05:13:17Z - John Hoff

Main-thread responses to the review, all to be handled during execution:

1. PyPI README bootstrap claim: state the fresh worktree exception there too, and search all changed documents for any other "agents never run bootstrap" wording.
2. Worked example: show both travels, crediting q030-q032 to the mutation-testing run and q033 to the unit-test-smells run.
3. Quickstart wanderer section: say that a run needs a new session rooted in the wanderer's worktree, and that definitions change through world-manager in a planning session or campaign encounter.
4. README lists: complete every list of record types and world-planner's triage scope, not only the ones the requirements name.
5. Exploration commands: use --include-archived where the live list is empty.
6. Demo packages: both have regions. demo-api carries the lore demo-api-uses-cac-core-directly, and demo-ui has none. Read that lore before changing the demo-api README.
7. Changelog comparison: state at completion which campaigns were compared and what was added.

### Message - 2026-12-23T05:17:59Z - John Hoff

Work and verification finished; awaiting the developer's reading and confirmation.

- Changelog: compared with every campaign from c010 to c027. Added a new introduction and entries for Git worktree support (c013) and quests (c014), corrected the bootstrap statement, and added quests to the planning session entry. c017, c019, c022, c023 and c025 changed nothing in the released package's behavior, so they have no entry of their own.
- README: eleven record types, Wanderer Guide link, complete record lists, quest triage, archived records in the exploration commands, and a c027 worked example that credits q030-q032 to mutation-testing and q033 to unit-test-smells.
- Quickstart: new "Send out a wanderer" section, rNNN and qNNN references, and the fresh worktree exception.
- PyPI page: uv install, four skills, quests, wanderers and travels, Wanderer Guide link, and the fresh worktree exception.
- CLAUDE.md, AGENTS.md and both demo READMEs: reviewed, no stale statement found, unchanged.
- Checks: all 25 README exploration and example commands ran and match the text; new commands confirmed with --help; no broken file links; no listed stale statement remains (the one match is the historical 0.3.0 changelog entry). All 2,279 tests pass, run in eight parallel groups with the total checked against a full collection. Ruff is clean.

### Message - 2026-12-23T05:18:03Z - John Hoff

Correction to the previous message: the README exploration section and worked example contain 23 commands, not 25. All 23 ran and match the text.

### Completed - 2026-12-23T05:20:01Z - John Hoff

The developer read the documentation and confirmed completion. The README, Quickstart, PyPI page and unreleased changelog describe everything shipping in 0.5.0. The release gate also passed on Python 3.11 to 3.14 at version 0.4.0 (2,246 core package tests on 3.14); e002 repeats it on the final version.
