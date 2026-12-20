---
archived: false
bosses:
- b018-review-recommended-action
- b019-close-sqlite-connections
created_by: John Hoff
created_on: '2026-12-20T03:19:51Z'
name: c012-review-and-sqlite
status: draft
updated_by: John Hoff
updated_on: '2026-12-20T03:19:51Z'
---

## Purpose

Make independent encounter review more actionable and eliminate unclosed SQLite connection warnings in CAC. The two goals have independent deliverables and verification.

## Tactics

1. Start with b019, the more contained change. Establish a Python 3.14 warning baseline, inventory SQLite connection owners in CAC and its tests, and close connections deterministically while preserving transaction semantics, including recovery paths. Verify that the unclosed-database warnings disappear. Report any other warning sources separately and settle whether to tighten the test warning policy before changing it.
2. For b018, settle how PROCEED, REVISE, or ABANDON interacts with the lore verdict, automatic draft-to-reviewed transition, GM override, and recorded review message. Then synchronize the reviewer prompts and procedure across both packaged campaign-manager skill templates and the owning development guide and its mirrors. The developer handles redeployment. Keep enforcement in the workflow guidance.
3. Give each goal its own scripted encounter and verification. For b018, verify that each recommendation has a rationale, the developer's next step is clear, and the documented gate agrees across both skill flavors and guides. For both goals, run targeted checks, the full test suite, and Ruff before handoff.
