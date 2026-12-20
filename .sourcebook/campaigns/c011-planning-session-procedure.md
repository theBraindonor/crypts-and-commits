---
archived: false
bosses:
- b011-formal-planning-session-procedure
created_by: John Hoff
created_on: '2026-12-20T02:11:17Z'
name: c011-planning-session-procedure
status: completed
updated_by: John Hoff
updated_on: '2026-12-20T02:31:04Z'
---

# c011 — Planning session procedure

## Objective

Deliver b011: give world-planner a fixed, ordered planning-session procedure (review main vs planning, triage and archive rulings, triage and archive rumors, archive completed work, review remaining bosses, open a PR to main listing campaign-ready bosses, keep the planning branch), carried in the packaged skill templates and the owning docs.

## Added scope: planning never starts without developer confirmation

Added by the developer when selecting b011 (2026-12-19), recorded here instead of refining b011 on the planning branch.

**Problem.** Twice now the agent has started a planning session on its own right after merging a PR into main, without asking. The likely trigger is packaged guidance that reads as the agent's next task after integration: `templates/docs/branching-guide.md` step 7 ("Synchronize planning from accepted main. Triage integrated open rumors…"), and the world-planner skill sections that begin "On synchronized planning…".

**Requirement.** A planning session (switching to or synchronizing the planning branch, triaging rumors or rulings, archiving, boss review) never starts without the developer's explicit confirmation. This holds immediately after a merge into the merge target: the agent reports the integration and may *offer* planning, then waits for a yes. Invoking a skill or completing a campaign is not that confirmation.

**Success conditions (in addition to b011's).**
- Both world-planner skill flavours (`templates/skills/{claude,codex}/world_planner/SKILL.md`) state the confirmation rule at the start of the planning-session procedure.
- Both campaign-manager flavours state that after integration the agent offers planning rather than starting it.
- Post-merge text in `branching-guide.md`, `planning-workflow.md` and `development-workflow.md` (and any other mirror found) reads as an offer requiring confirmation, not an automatic next step; shared rules stay synchronized per `workflow-doc-source-of-truth`.
- Deployed skill copies are not edited; the developer redeploys via `cac bootstrap init`.
- Tests and ruff clean.

## Open question carried from b011

Should the procedure ask for developer approval once per step, or run the mechanical steps and then batch all decisions into a single proposal (as the 2026-12-19 session did)? To be settled with the developer while drafting the first encounter. Either way, the confirmation to *start* the session is separate and always required.

## Tactics

- Likely one or two encounters in the `crypts-and-commits` region: (1) skill templates (both flavours, world-planner and campaign-manager); (2) packaged docs (planning-workflow as owner, branching-guide, development-workflow mirrors) and any tests that pin template/doc text. Could be a single encounter if small.
- Hand-run the 2026-12-19 planning session as the worked example for the procedure's shape.
- Update CHANGELOG as usual.

## Out of scope

- Any code-level enforcement (endpoints stay branch-agnostic; this is skill guidance).
- Running a planning session as part of this campaign.

## Log

### Completed - 2026-12-20T02:31:04Z - John Hoff

## Postmortem

**Delivered.** b011 in one encounter (e001): world-planner (both flavours) and planning-workflow.md define a fixed, ordered planning session (review and synchronize; triage rulings; triage rumors; archive completed work; review remaining bosses; PR to the merge target listing campaign-ready bosses, keeping the planning branch). Added developer scope: a planning session never starts without the developer's direct confirmation, including right after a merge into main; agents report the integration and offer planning. campaign-manager, development-workflow, branching-guide and migration-guide were aligned, with a regression test pinning the rule's key phrases in both skill flavours and three docs, plus a CHANGELOG entry.

**Decisions (rulings, to triage in a later planning session).** c011-e000-per-step-planning-approval: approval is per step, not batched, because batching would let the agent make significant sourcebook decisions without developer input. c011-e001-only-direct-confirmation-counts: only a direct confirmation of the presented step authorizes it; any other reply, including an ad-hoc planning request, revises the plan and asks again.

**What went well.** The independent review's six notes caught gaps the plan missed (the "Actions not separately gated" mirror, the Ownership authorization paragraph, mirrored Orient wording, an extra branching-guide sentence), all folded in during execution. Recording the added requirement in the campaign body instead of refining b011 on planning kept the work moving.

**Follow-ups.** Developer redeploys skills with `cac bootstrap init` so this repo's deployed copies carry the new rule. The branching guide's worked example still lists rumor triage before ruling triage, unlike the procedure's order; it defers to planning-workflow, so this is cosmetic. Phase guides are at 38,331 / 34,679 characters, leaving planning-workflow little headroom under the 40,000 cap.
