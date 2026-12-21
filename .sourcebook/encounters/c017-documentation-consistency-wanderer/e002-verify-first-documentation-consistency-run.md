---
archived: false
campaign: c017-documentation-consistency-wanderer
created_by: John Hoff
created_on: '2026-12-21T06:20:47Z'
depends_on:
- e001-define-documentation-consistency-wanderer
kind: scripted
name: e002-verify-first-documentation-consistency-run
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-21T18:31:46Z'
---

## Requirements

Set up the long-lived `wanderer-documentation-consistency` worktree from the accepted `main` containing the enabled definition from c017/e001. Verify the first authorized run in a fresh Codex session rooted there. The run must record one travel, check for duplicate quests, and publish exactly one pull request into `main` whose changes are limited to the travel and any quests. Campaign oversight and lifecycle records remain on the campaign execution branch.

## Rationale

b022 requires an end-to-end trial of the integrated wanderer workflow. A checkout-local session verifies the isolation boundary and the read-only workload allows us to check that the run publishes only its findings and log. A successful run may find no inconsistencies, provided its travel records that outcome.

## Plan

1. After the developer authorizes setup, verify that the enabled definition is integrated and resolve the worktree's branch and path. Reuse an existing valid worktree if present. From the main checkout, create a linked worktree based on the synchronized merge target using the Wanderer Guide and Branching Guide. Preserve pending campaign edits when preparing the main checkout.
2. For a fresh linked worktree only, from its root install with `uv sync --locked`, confirm the interpreter is under that worktree, confirm `cac world get` succeeds, bootstrap once, rebuild the CAC index, and verify it is fresh. Initialize and verify CodeGraph for the worktree. Report any tracked skill-copy changes from bootstrap and resolve any dirty-tree blocker with the developer before running.
3. Start a fresh Codex session rooted in the wanderer worktree and verify both CAC and CodeGraph resolve that checkout. The developer handles any project or hook trust prompts and authorizes this one run from that session. Use the integrated `documentation-consistency` definition and follow the Wanderer Guide for preconditions, synchronization, travel, duplicate checking, any quest capture, cleanup, and publication. The campaign session reads the returned evidence and does not drive the run through its own checkout's MCP server.
4. Verify the resulting travel, any quests and the single run PR. For a clean outcome, verify the travel records the inspected scope and no findings. For findings, verify each quest names its travel and starting commit and gives both source locations and the rule owner. Record the run evidence in the campaign. If the run stops or there is no PR, record the blocker and leave this encounter open.

## Verification

- Confirm the worktree follows the configured merge target, uses branch `wanderer-documentation-consistency`, and starts the run from a clean checkout with the enabled definition present. Verify CAC and CodeGraph isolation before starting the travel.
- Confirm the travel records the run's starting commit, progress, and outcome. Check duplicate handling evidence and inspect any offered quests through CAC tools.
- Verify the single run PR targets `main`, requests a merge commit, and changes only the travel and quests listed in the run report. Verify the run worktree is clean after publication. Integration of the run PR is a developer action.
- Before requesting encounter completion, run `uv run pytest -q`, `uv run ruff check .`, and `uv run ruff format --check .` on the campaign checkout. Resolve failures under `clean-tests-and-lint` and record verification evidence.

## Log

### Review - 2026-12-21T06:24:28Z - John Hoff

PASS-WITH-NOTES. The draft follows the owning guides, preserves separate developer authorization for setup and the first run, keeps campaign records on the execution branch, limits the run PR to its travel and any quests, and retains the full test and lint gate. Proceed once the enabled definition from `c017/e001` is confirmed on accepted `main`. Apply the same-session bootstrap exception only to a worktree the assistant created at the developer’s request, exclude incidental skill-copy changes from the PR, and verify CAC and CodeGraph against checkout-specific evidence in the fresh developer-started session before starting the travel.

### Message - 2026-12-21T06:24:29Z - John Hoff

Main-thread disposition: Proceed as reviewed. The definition-only PR #37 merged into main at c775da9. The e001 record documents verification that the enabled definition on origin/main matches the approved record; recheck it at setup. Apply bootstrap only from the root of a fresh linked worktree created by this assistant in this authorized session, and report incidental tracked skill-copy changes and resolve any dirty checkout before the run. Have the developer start a fresh session in the wanderer worktree. Compare the CAC index status with the worktree CLI result and verify checkout isolation with a distinguishing record or the server launch path. Verify that the CodeGraph project and an explore result resolve the worktree. Preserve the full campaign test and lint gate.

### Message - 2026-12-21T06:28:38Z - John Hoff

Setup verified. Created the linked worktree C:/Repos/Braindonor.Net/crypts-and-commits-wanderer-documentation-consistency on branch wanderer-documentation-consistency from synchronized main at c775da9d39bd87f7aeb77bb6316244cef324b588. Installed the locked environment and verified the interpreter and enabled definition from that worktree. Bootstrapped the fresh worktree in the same session, rebuilt CAC (267 records, fresh), and initialized CodeGraph (192 files, correct project path and up to date). The worktree is clean, with no tracked skill-copy changes. Worktree CLI reports c017 draft, while this campaign checkout reports c017 open, providing a distinguishing record for the fresh-session CAC isolation check. Awaiting developer to start a fresh Codex session rooted in the worktree and authorize the one run.

### Message - 2026-12-21T18:29:23Z - John Hoff

Verified four worktree trials against enabled-definition baseline c775da9. The first Codex run was travel documentation-consistency-20261221T063228Z (eb22112, PR #38). The second Codex run was documentation-consistency-20261221T155015Z (97ad38c, PR #39). The Claude runs were documentation-consistency-20261221T160543Z (17232ca, PR #40) and documentation-consistency-20261221T181929Z (a46ed7a, PR #41). Read all four historical travel logs and all 11 quest records through CAC. Each travel records its start, inspected scope, duplicate checks against an empty per-run inventory, and outcome. Each quest links its travel and starting commit and identifies the conflicting statements and rule owner. GitHub confirms each PR targeted main, requested a merge commit, and added exactly one travel and its linked quests. PRs #38–#40 closed unmerged; #41 merged as e8055cc with a46ed7a as its second parent, integrating one travel and three quests. The linked worktree is clean and matches its tracked run head. The Codex app identifies the first run's session as rooted in the linked worktree. The initial setup log confirms checkout-local CAC and CodeGraph checks from the worktree; a separate fresh-session MCP query before the first travel was not evidenced in the available run handoff. Earlier PRs contain related and additional findings. Because the runs started from the same baseline without earlier trials integrated, those trials do not demonstrate deduplication against an already integrated quest.

### Message - 2026-12-21T18:29:32Z - John Hoff

Campaign checkout verification passed. `uv run pytest -q`: 2,045 passed with the two known b021 phase-guide length warnings (development 41,024 characters and planning 43,924). `uv run ruff check .`: all checks passed. `uv run ruff format --check .`: 490 files already formatted. Encounter remains open pending developer confirmation.

### Completed - 2026-12-21T18:31:46Z - John Hoff

Developer accepted the recorded verification limits and confirmed that this trial was aimed at autonomous, repeatable maintenance in a long-lived worktree. Two Codex and two Claude trials each published a single travel-and-quests PR; PR #41 integrated through a merge commit. Full campaign checkout checks passed (2,045 tests, two known phase-guide length warnings, Ruff lint and format checks green). Improving the maintenance output is deferred to later work. See ruling c017-e002-autonomy-first.
