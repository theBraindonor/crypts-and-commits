---
archived: false
campaign: c011-planning-session-procedure
created_by: John Hoff
created_on: '2026-12-19T22:35:59Z'
depends_on: []
name: b011-formal-planning-session-procedure
status: vanquished
summary: 'Give world-planner a fixed, ordered planning-session procedure: review main
  vs planning (mostly completed campaigns), triage and archive every unarchived ruling,
  triage and archive every rumor, archive completed campaigns/encounters/bosses, review
  remaining bosses for clarity, dependencies and readiness, then open a PR to main
  listing campaign-ready bosses, keeping the planning branch.'
updated_by: John Hoff
updated_on: '2026-12-20T02:31:04Z'
---

## Goal

Every planning session follows the same ordered procedure, driven by the world-planner skill, instead of a different improvised process each time. Source: r017.

## Procedure to encode

1. **Review what changed.** Compare the merge target (`main`) with the planning branch to inform the developer and the agent's context. Usually this means reading completed campaigns' postmortems, not source code. Synchronize planning with the merge target.
2. **Triage every unarchived ruling.** Resolve each where possible (canonize into lore/region/world changes, or note why none is needed) and archive it. The aim is to fold rulings into the sourcebook and archive the ones that are not really relevant.
3. **Triage every rumor.** Same aim: promote to a boss, dismiss with a reason or renumber collisions, then archive resolved rumors (including previously promoted rumors whose bosses are done).
4. **Archive all completed work**: campaigns, their encounters, and vanquished bosses.
5. **Review all remaining bosses.** Identify what needs clarification, check dependency chains, answer open questions, and end with a clear set of campaign-ready bosses.
6. **Open a PR to the merge target** whose description lists the bosses that are ideal campaign candidates. The planning branch is long-lived and is not deleted after merge.

## Success conditions

- `templates/skills/{claude,codex}/world_planner/SKILL.md` describe this procedure as the default shape of a planning session. Deployed copies are not edited.
- `planning-workflow.md` carries the same procedure (owning doc), with `branching-guide.md` stating explicitly that the planning branch is kept after merge; mirrors stay consistent (`workflow-doc-source-of-truth`).
- "Where possible" is explicit: items needing a developer decision that cannot be made in-session stay open and are surfaced in the PR description.
- Tests and ruff clean.

## Notes

- The 2026-12-19 planning session was run by hand against r017 and is a worked example: steps 1, 2 and 4 were mechanical; step 3 and step 5 needed developer decisions batched into one exchange.
- Step 6 relies on the existing practice that planning changes go through a PR even with no reviewer.

## Open questions

- Should the procedure ask for developer approval once per step, or batch decisions (as the 2026-12-19 session did) into a single proposal after the mechanical steps?
