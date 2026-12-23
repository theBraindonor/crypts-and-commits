---
archived: false
boss: b029-guide-routing-and-setup-fixes
created_by: John Hoff
created_on: '2026-12-23T00:06:26Z'
history:
- action: promote
  by: John Hoff
  message: 'Planning 2026-12-22: added to b029, which edits the same wanderer guide
    and templates. A run lists side observations in its pull request and final report;
    quests stay strict.'
  'on': '2026-12-23T02:18:12Z'
name: r034-show-wanderer-side-observations
origin: Developer (GM) and assistant, joint review of six wanderer runs in c023/e001,
  2026-12-22
resolution: 'Planning 2026-12-22: added to b029, which edits the same wanderer guide
  and templates. A run lists side observations in its pull request and final report;
  quests stay strict.'
status: promoted
summary: A wanderer can only log a useful observation that falls outside its definition,
  so the developer sees it only by reading the travel. The second example (r032) was
  a real gap. Showing these observations to the developer, perhaps in the pull request
  text, might be enough.
updated_by: John Hoff
updated_on: '2026-12-23T02:18:12Z'
---

# Show a wanderer's side observations to the developer

## Observation

A wanderer's definition limits what it may offer as a quest. Anything else it notices goes only into its travel, which planning does not triage. There are now two examples, both from `unit-test-smells`:

- **r031:** a possible weakness in a coupling test. It was dismissed, because no behavior was at risk.
- **r032:** a test that cannot tell whether a failed index rebuild was rolled back. Travel `unit-test-smells-20261222T224732Z` said it "deserves the developer's attention" but could not offer it. Planning found it only by reading the travel, and a mutation check then confirmed the gap: the full suite passed without the rollback.

r030 raised this idea after the first example and was dismissed on 2026-12-22. Its dismissal said that b025's review would show whether wanderers keep missing things that matter. r032 is the first one that did matter.

## Things planning should consider

- Keep quests strict. Side observations should not become weak quests.
- A light option is for a run to list them in its final report and pull request text, so the developer can ask for a rumor.
- Two examples from one wanderer are thin evidence, so a small change fits better than a new mechanism.
- It would apply to every wanderer, so it probably belongs in the Wanderer Guide and both wanderer skill templates.
