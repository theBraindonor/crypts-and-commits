---
assigned_regions:
- crypts-and-commits
assigned_to_world: false
created_by: John Hoff
created_on: '2026-07-28T03:52:47Z'
enabled: true
name: skills-authored-only-in-templates
summary: .claude/skills/ and .agents/skills/ are deployed artifacts, never edited
  directly. All skill changes go in packages/crypts-and-commits/src/cac/core/templates/skills/{claude,codex}/**,
  then the developer (never the agent) deploys them via `cac bootstrap init`. Check
  when an encounter's Plan touches skill behavior or wording.
updated_by: John Hoff
updated_on: '2026-12-21T04:19:13Z'
---

# Skills Are Authored Only in Templates

The working skill copies at `.claude/skills/` and `.agents/skills/` in this
repository are **deployed artifacts, not source**. They must never be edited
directly - not with `Edit`/`Write`, not via shell redirection or `sed -i`, no
matter how small the change.

All skill content changes are made in exactly one place:
`packages/crypts-and-commits/src/cac/core/templates/skills/{claude,codex}/{world_manager,world_planner,campaign_manager,wanderer}/SKILL.md`.
Once a template is edited, the developer - never the agent - deploys it into
the working copies by running `cac bootstrap init`
(`skills_core.deploy_skills` overwrites every deployed `SKILL.md`
unconditionally on each run). This is the same developer-only invocation
rule that already applies to bootstrap as a whole.

Bootstrapping a fresh linked worktree under the narrow assistant exception
(see `cli-mcp-parity`) also refreshes that checkout's deployed skill copies as
a side effect. The assistant reports any tracked skill-copy changes this causes
and never adopts them as its own intended change. It is not a way to deploy
edited templates.

This supersedes any prior practice of hand-editing `.claude/skills/` or
`.agents/skills/` directly and separately back-porting the change into the
matching template. Templates are the only source of truth for skill content;
the working copies exist only to be overwritten.

**Skill-behavior tuning exception.** Some skill changes can only be judged by
their behavior, and that only shows after the developer redeploys and starts a
fresh session. During a campaign tuning that kind of behavior, the developer may
direct the agent to edit the skill templates (and the skill tests that pin their
text) directly, before the encounter that defines the change is revised or
re-reviewed. Each such edit is captured as a ruling at the time. The encounter
stays in `draft` and is then revised to cover the edit, so the change is still
recorded and reviewed in that encounter. Packaged docs that lag the templates in
the meantime are brought into line by that same encounter
(`workflow-doc-source-of-truth`). The exception covers skill templates only. It
is not a general license to change code outside an opened encounter, and
deployment stays developer-run.

When reviewing any encounter whose Plan touches skill behavior or wording:
confirm the Plan edits the template path, not the deployed `.claude/skills/`
or `.agents/skills/` path, and confirm it asks the developer to run
`cac bootstrap init` to deploy the change rather than attempting to deploy
it itself.
