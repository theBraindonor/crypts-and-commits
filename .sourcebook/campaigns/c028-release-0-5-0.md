---
archived: false
bosses: []
created_by: John Hoff
created_on: '2026-12-23T05:09:46Z'
name: c028-release-0-5-0
status: completed
updated_by: John Hoff
updated_on: '2026-12-23T05:36:13Z'
---

# c028 Release 0.5.0: Wandering Around with Crypts and Commits

## Objective

Make the repository ready for the developer to release 0.5.0. The release is titled "Wandering Around with Crypts and Commits" (chosen by the developer), because wanderers are its headline feature. This is a bossless release campaign, like c009 for 0.4.0. No `cac` behavior changes.

## Tactics

Two scripted encounters, in order.

1. **e001, documentation.** Bring the documents that ship outside the MCP server up to date: `README.md`, `docs/QUICKSTART.md`, `packages/crypts-and-commits/README.md` (the PyPI page) and `docs/CHANGELOG.md`. Review `CLAUDE.md`, `AGENTS.md` and the two demo READMEs and fix what is stale.
2. **e002, version and release check.** Set 0.5.0 in the root, core and demo-api `pyproject.toml` files and in demo-ui's `package.json` and lockfile (still at 0.3.0), refresh `uv.lock`, date and title the changelog entry, run the release gate (`uv run nox`), build and inspect the package, and try the build in an empty project.

## Constraints

- The packaged guides served by `docs_get` are considered current. If the review finds a defect in one, tell the developer before changing it.
- If a check finds a product bug, stop and decide with the developer.
- The clean install trial needs `cac bootstrap init` in an empty project. The developer runs it, or explicitly allows it for that trial.

## Out of scope

- Merging, tagging `v0.5.0`, creating the GitHub release and publishing to PyPI. The developer does these after the campaign is integrated, unless they ask otherwise.
- r033 (trying wanderers in other projects) and r016 (end-to-end test wanderer).

## Success conditions

- The documents above describe everything shipping in 0.5.0, and their claims match the code.
- Every version marking reads 0.5.0, and the changelog has a dated and titled 0.5.0 entry.
- `uv run nox`, `uv run pytest -q` and ruff pass, and the built package installs and works in an empty project.

## Log

### Completed - 2026-12-23T05:36:13Z - John Hoff

The repository is ready for the developer to release 0.5.0, "Wandering Around with Crypts and Commits". Both encounters are complete.

- **Documentation (e001):** the README, Quickstart, PyPI page and changelog now explain quests, wanderers and travels. The changelog was compared with every campaign from c010 to c027 and gained the two missing features, Git worktree support (c013) and quests (c014). The README's worked example now uses c027, whose records are archived and will not change.
- **Version and release check (e002):** every version marking reads 0.5.0, including demo-ui, which 0.4.0 had skipped. The changelog entry is titled and dated 2026-12-22.

Verification: the release gate passes on Python 3.11 to 3.14 (2,246 tests each), all 2,279 tests pass, and ruff and the demo-ui checks are clean. The wheel and source distribution match the source. The wheel worked in a new project and as an upgrade from 0.4.0 that kept existing records. No product defect was found.

What worked: the independent reviews added checks the plans had missed, such as the bootstrap wording on the PyPI page, the contents of the source distribution and the registered MCP launcher. Running the four Python versions side by side cut the gate from 12 minutes to 4.

What to improve: on Windows, a version change cannot be installed while an MCP server from the same checkout is running. Disable the server before uv sync.

Limits: the trials ran on Windows only.

What remains: the developer merges, tags v0.5.0, creates the GitHub release and publishes to PyPI. If that happens on a later day, the changelog date needs updating. r033, trying wanderers in other projects, can be planned once 0.5.0 is published.
