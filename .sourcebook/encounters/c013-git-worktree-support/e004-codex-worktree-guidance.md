---
archived: false
campaign: c013-git-worktree-support
created_by: John Hoff
created_on: '2026-12-20T05:24:39Z'
depends_on:
- e003-claude-worktree-guidance
kind: scripted
name: e004-codex-worktree-guidance
regions:
- crypts-and-commits
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T05:33:57Z'
---

## Requirements

Finish the Codex side of Git worktree creation guidance using the completed Codex spike (c013/e001) and the shared procedure in c013/e003. Add the Codex portion of the packaged branching guide, the three Codex skill templates, and the repository's AGENTS.md. Keep CodeGraph initialization in the repository instructions. Scope is worktree creation through checkout-local verification. The later wanderer campaigns own ongoing work, branch synchronization, PR flow, and reduced-approval operation.

The developer approved the same narrow bootstrap permission for Codex as for Claude Code in ruling `c013-e004-codex-agent-may-bootstrap-fresh-worktree`. It permits `cac bootstrap init` only from the root of a fresh linked Git worktree Codex created in the current session at the developer's request, after environment setup (`uv sync --locked` in this repository). Bootstrap stays developer-only in every other case, including the primary checkout, ordinary scratch, test or temporary directories, repairing a missing or broken sourcebook, and deliberately redeploying edited skill templates into an existing checkout. This permission does not authorize bypassing sandbox or client trust checks.

## Rationale

The Codex spike proved that the committed world can be read with the CLI once the checkout-local environment exists. A fresh checkout had no local Codex MCP registration until developer-run bootstrap created it. A new Codex session rooted in the worktree then reported c013 as draft while the source checkout reported it open. Both spikes also showed that bootstrap can refresh tracked deployed skill copies as a side effect. Record that refresh and exclude it from the intended change. The Claude bootstrap ruling and e003 GM override are specific to e003. The Codex exception has its own ruling, and the independent reviewer should evaluate the applicable lore as it stands. Any resulting REJECT is handled through the standard review gates.

## Plan

1. Use the worktree procedure in `packages/crypts-and-commits/src/cac/core/templates/docs/branching-guide.md`. Add a Codex setup subsection explaining project-local `.codex/config.toml`, the package-manager launcher, a fresh session in the worktree, and checkout-local MCP evidence using the spike's status difference and fresh index. Explain reviewing and trusting the generated patch guard if Codex asks, and obtaining sandbox access when the new checkout or package cache is outside the writable roots. Document the observed Windows Git ownership symptom and the per-command, checkout-specific workaround for a worktree the developer authorized. Keep trust and ownership language tied to these conditions. The spike verified MCP calls and worktree isolation, but did not measure a first-run trust prompt with a patch attempt.
2. State the approved policy and its limits consistently in AGENTS.md, the Codex campaign_manager, world_manager and world_planner templates under `packages/crypts-and-commits/src/cac/core/templates/skills/codex/`, and the shared branching, phase, tool reference and migration guides where they currently label the exception Claude-only. Preserve the existing Claude-specific guidance and the CLI-only contract for bootstrap and index rebuild. Keep `CLAUDE.md` applicable to Claude and keep Codex-specific overrides in AGENTS.md. Leave world and lore changes for planning-branch triage of the applicable rulings.
3. In AGENTS.md, document the repository-specific `codegraph init` step from the new worktree's root, with the initialized project path checked by `codegraph status` and the new Codex session's MCP result checked against the worktree. Keep CodeGraph out of CAC's packaged worktree instructions.
4. Extend the existing documentation and skill assertions in `packages/crypts-and-commits/tests/core/test_skills.py` where needed to catch an inconsistent Codex permission or missing procedure. Use the existing phase-guide size tests in `packages/crypts-and-commits/tests/core/test_docs.py`. Ask the developer to run the primary checkout's bootstrap after the template changes to redeploy the skills. Use the packaged templates for edits and the developer's redeployment for the installed copies.

## Verification

- Compare the guidance against the recorded commands, resolved launch context, coverage limits, and checkout-local results in c013/e001 and e002.
- Verify the approved bootstrap policy uses the same limits across AGENTS.md, the Codex templates and the affected shared guides. Check that Claude guidance and encounter gates remain consistent and that there are no CLI, MCP or bootstrap implementation changes.
- Verify that repository-specific CodeGraph guidance stays in the root instructions, and that the phase guides each remain within 40,000 characters.
- Run the targeted skill and documentation tests first, then `uv run pytest -q`, `uv run ruff check .`, and `uv run ruff format --check .`. After the developer redeploys, confirm the installed Codex skills match their packaged templates.

## Log

### Review - 2026-12-20T05:28:30Z - John Hoff

REJECT. The draft preserves the CLI-only command surface, template-only authoring, developer-run redeployment, and verification gates. The proposed Codex fresh-worktree bootstrap exception conflicts with the enabled `cli-mcp-parity` rule and the phase-guide prohibition in `workflow-doc-source-of-truth`. Revise the draft or resolve the conflict through the standard developer review gate. The recorded Codex ruling supports the rationale for the exception, while the prior Claude review override applies to e003.

Recommended action: REVISE — Resolve the conflict between the proposed Codex authorization and the enabled bootstrap lore before proceeding.

GM OVERRIDE: The developer explicitly directed that e004 follow the e003 path and override the rejection. The Codex exception is a deliberate developer policy recorded in c013-e004-codex-agent-may-bootstrap-fresh-worktree. The conflicting lore will be reconciled during planning triage. Override recorded in c013-e004-gm-override-bootstrap-lore-conflict.

### Opened - 2026-12-20T05:28:44Z - John Hoff

Developer approved opening the Codex worktree guidance encounter.

### Message - 2026-12-20T05:33:29Z - John Hoff

Implemented and verified Codex worktree creation guidance. The branching guide now covers Codex's project-local MCP and patch guard setup, a fresh session rooted at the worktree, checkout-local MCP evidence, conditional project and hook trust, sandbox access, and the Windows Git safe.directory workaround scoped to the verified checkout and command. Both phase guides, the tool reference, and the migration guide now reflect the approved Claude Code and Codex fresh-worktree bootstrap exception. Updated all three packaged Codex skills and AGENTS.md; CodeGraph setup stays in repository instructions. The shared procedure checks cac world get before bootstrap and asks the developer to handle a missing or broken sourcebook. Verified the documentation against c013/e001 and e002. Hook-trust prompts are documented as conditional because the spike did not exercise first-run patch-hook trust. No changes to Claude instructions or templates, CLI or MCP behavior, bootstrap code, encounter gates, or world and lore. The developer redeployed in the primary checkout and all three installed Codex skill files match their templates byte for byte. The targeted skill and documentation tests passed (68), the full suite passed (1,846), Ruff lint passed, all 423 files passed the Ruff format check, and git diff --check passed. Both phase guides are below the 40,000-character cap.

### Completed - 2026-12-20T05:33:57Z - John Hoff

Developer approved completion. The Codex worktree guidance and approved bootstrap exception were implemented and redeployed. All 1,846 tests passed, Ruff lint and formatting checks passed, and the deployed Codex skills match the templates.
