import asyncio
import fnmatch
import os
import re
import subprocess
from pathlib import Path

import frontmatter
import pytest
from cac.cli.app import app
from cac.core import config, docs, skills, templates
from cac.mcp import server
from typer.main import get_command


def test_deploy_skills_creates_all_flavor_files(tmp_path: Path) -> None:
    results = skills.deploy_skills(tmp_path)

    expected_paths = {
        tmp_path / ".claude" / "skills" / "world-manager" / "SKILL.md",
        tmp_path / ".claude" / "skills" / "world-planner" / "SKILL.md",
        tmp_path / ".claude" / "skills" / "campaign-manager" / "SKILL.md",
        tmp_path / ".claude" / "skills" / "wanderer" / "SKILL.md",
        tmp_path / ".agents" / "skills" / "world-manager" / "SKILL.md",
        tmp_path / ".agents" / "skills" / "world-planner" / "SKILL.md",
        tmp_path / ".agents" / "skills" / "campaign-manager" / "SKILL.md",
        tmp_path / ".agents" / "skills" / "wanderer" / "SKILL.md",
    }
    result_paths = {path for path, _ in results}
    assert result_paths == expected_paths
    assert all(changed for _, changed in results)
    for path in expected_paths:
        assert path.is_file()
        assert path.read_text(encoding="utf-8").startswith("---\n")


def test_deploy_skills_second_run_reports_unchanged(tmp_path: Path) -> None:
    skills.deploy_skills(tmp_path)

    results = skills.deploy_skills(tmp_path)

    assert all(changed is False for _, changed in results)


def test_deploy_skills_overwrites_local_modifications(tmp_path: Path) -> None:
    skills.deploy_skills(tmp_path)
    world_manager_path = tmp_path / ".claude" / "skills" / "world-manager" / "SKILL.md"
    world_manager_path.write_text("locally modified content", encoding="utf-8")

    results = skills.deploy_skills(tmp_path)

    changed_by_path = dict(results)
    assert changed_by_path[world_manager_path] is True
    assert world_manager_path.read_text(encoding="utf-8") != "locally modified content"
    assert world_manager_path.read_text(encoding="utf-8").startswith("---\n")


@pytest.mark.parametrize("flavor", ["claude", "codex"])
@pytest.mark.parametrize("name", config.SKILL_NAMES)
def test_packaged_skill_metadata_and_callable_examples_match_interfaces(flavor, name):
    body = templates.load(f"skills.{flavor}.{name.replace('-', '_')}", "SKILL.md")
    skill = frontmatter.loads(body)
    assert skill["name"] == name and isinstance(skill["description"], str) and skill["description"].strip()
    allowed = {"name", "description", "allowed-tools"} if flavor == "claude" else {"name", "description"}
    assert set(skill.metadata) <= allowed
    if flavor == "claude":
        assert isinstance(skill["allowed-tools"], str)
    tool_names = {tool.name for tool in asyncio.run(server.mcp.list_tools())}
    prefixed = set(re.findall(r"mcp__crypts-and-commits__([a-z_]+)", body))
    assert prefixed <= tool_names
    normalized = body.replace("mcp__crypts-and-commits__", "")
    calls = set(
        re.findall(
            r"\b((?:boss|campaign|encounter|world|lore|region|prime|rumor|quest|ruling|wanderer|travel|docs|index)_[a-z_]+)\(",
            normalized,
        )
    )
    assert calls and calls <= tool_names
    cli = get_command(app)
    examples = re.findall(r"\bcac ([a-z-]+) ([a-z-]+)", body)
    assert examples
    for group, command in examples:
        assert group in cli.commands, (name, group)
        assert command in cli.commands[group].commands, (name, group, command)
    doc_targets = set(re.findall(r'docs_get\("([a-z-]+)"\)', normalized))
    doc_targets.update(re.findall(r"\bcac docs get ([a-z][a-z-]*)", body))
    assert doc_targets <= {name for name, _ in docs.list_docs()}, (flavor, name, doc_targets)
    phase = {
        "world-planner": "planning-workflow",
        "campaign-manager": "development-workflow",
        "wanderer": "wanderer-guide",
    }.get(name)
    if phase:
        assert phase in doc_targets
        if name == "wanderer":
            assert {"tool-reference", "branching-guide"} <= doc_targets
    else:
        assert {"planning-workflow", "development-workflow"} <= doc_targets


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_campaign_templates_keep_separate_encounter_approval_gates(flavor):
    body = templates.load(f"skills.{flavor}.campaign_manager", "SKILL.md")
    assert "Get the user's explicit approval before spawning" in body
    assert "wait for an explicit yes" in body
    assert "get the user's explicit approval again" in body
    opening = body.split("**`reviewed` → `open`**", 1)[1].split("\n\n", 1)[0]
    assert "get explicit approval from the user" in opening
    closing = body.split("**`open` → `completed`**", 1)[1].split("\n\n", 1)[0]
    assert "confirm with the user before marking it complete" in closing


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_campaign_review_recommendation_preserves_developer_choice(flavor):
    body = templates.load(f"skills.{flavor}.campaign_manager", "SKILL.md")
    handoff, reviewer_prompt = body.split("#### Reviewer subagent prompt template", 1)

    assert "Propose one response to every finding and note, with a reason" in handoff
    assert "change the draft, handle it during execution, record a rumor or ruling, or defer it to planning" in handoff
    assert "give your own overall recommendation for the encounter" in handoff
    assert "including **PASS-WITH-NOTES** with **PROCEED**" in handoff
    assert (
        "Only **PASS-WITH-NOTES** with **PROCEED** where none of your proposed responses changes the draft "
        "moves automatically to `reviewed`"
    ) in handoff
    assert "including any proposed draft change, keep the encounter in `draft`" in handoff
    assert "wait for the developer's direction before editing or abandoning the draft" in handoff
    assert "If the developer directs proceeding with the unchanged draft" in handoff
    assert "and the developer declines it, record that passing review and move to `reviewed`" in handoff
    assert "each response you proposed to handle during execution, so it survives the lock" in handoff
    assert "ask separately before opening" in handoff
    assert "end with exactly one action" in reviewer_prompt
    assert all(f"- {action} —" in reviewer_prompt for action in ("PROCEED", "REVISE", "ABANDON"))


def _handoff_sections(flavor: str) -> dict[str, str]:
    body = templates.load(f"skills.{flavor}.campaign_manager", "SKILL.md").replace("\r\n", "\n")
    draft = body.split("### Draft handoff\n", 1)[1].split("**`draft` → `reviewed`**", 1)[0]
    review = body.split("### Review handoff\n", 1)[1].split("#### Reviewer subagent prompt template", 1)[0]
    return {"draft": draft, "review": review}


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_campaign_templates_carry_draft_and_review_handoffs(flavor):
    sections = _handoff_sections(flavor)

    assert "before asking for approval to launch the independent review" in sections["draft"]
    assert "Apply this same standard to the review report below" in sections["draft"]
    assert "After every independent review" in sections["review"]
    assert "your proposed response to every finding and note" in sections["review"]
    assert "give your own overall recommendation with its reason" in sections["review"]
    assert "Keep your own proposed response distinct from the reviewer's recommendation" in sections["review"]


def test_campaign_template_handoffs_match_across_flavors():
    assert _handoff_sections("claude") == _handoff_sections("codex")


_PLANNING_CONFIRMATION = {
    ("skills.claude.world_planner", "SKILL.md"): (
        "## Planning session",
        "Planning starts only on the developer's direct confirmation",
    ),
    ("skills.codex.world_planner", "SKILL.md"): (
        "## Planning session",
        "Planning starts only on the developer's direct confirmation",
    ),
    ("skills.claude.campaign_manager", "SKILL.md"): ("offer a planning session", "direct confirmation"),
    ("skills.codex.campaign_manager", "SKILL.md"): ("offer a planning session", "direct confirmation"),
    ("docs", "planning-workflow.md"): ("### Planning session", "Only a direct confirmation of that plan"),
    ("docs", "development-workflow.md"): ("offer a planning session", "direct confirmation"),
    ("docs", "branching-guide.md"): ("offer the developer a planning session", "direct confirmation"),
}


@pytest.mark.parametrize(("package", "filename"), sorted(_PLANNING_CONFIRMATION))
def test_planning_never_starts_without_direct_confirmation(package, filename):
    body = templates.load(package, filename)
    for phrase in _PLANNING_CONFIRMATION[(package, filename)]:
        assert phrase in body, (package, filename, phrase)


_RULING_GUIDANCE = {
    "campaign-manager": (
        "ruling_create(",
        "Capture rulings",
        "GM override (REJECT only)",
        "NOT-REVIEWABLE** has no override",
    ),
    "world-planner": (
        "ruling_canonize(",
        "ruling_note(",
        "ruling_archive(",
        'ruling_list(status="recorded")',
        "triage recorded rulings into lore, region or world updates",
    ),
    "world-manager": ("recorded_rulings", "ruling_create("),
}


@pytest.mark.parametrize("flavor", ["claude", "codex"])
@pytest.mark.parametrize("name", sorted(_RULING_GUIDANCE))
def test_packaged_skills_carry_ruling_guidance(flavor, name):
    body = templates.load(f"skills.{flavor}.{name.replace('-', '_')}", "SKILL.md")
    for phrase in _RULING_GUIDANCE[name]:
        assert phrase in body, (flavor, name, phrase)


def test_every_skill_redeployment_preserves_unrelated_files(tmp_path):
    results = skills.deploy_skills(tmp_path)
    original = {path: path.read_bytes() for path, _ in results}
    for path in original:
        path.write_text("Local framework modification", encoding="utf-8")
    unrelated = tmp_path / ".agents" / "skills" / "custom.txt"
    unrelated.write_text("User resource", encoding="utf-8")
    assert all(changed for _, changed in skills.deploy_skills(tmp_path))
    assert all(path.read_bytes() == value for path, value in original.items())
    assert unrelated.read_text(encoding="utf-8") == "User resource"


_WORKTREE_BOOTSTRAP_EXCEPTION = {
    ("skills.claude.campaign_manager", "SKILL.md"): (
        "## Create a worktree",
        "This is the only bootstrap you may run",
        "a fresh linked worktree you created in this session at the developer's request",
        "Never bootstrap the primary checkout; scratch, test or temporary directories",
        "Report any tracked skill-copy changes",
    ),
    ("skills.claude.world_manager", "SKILL.md"): ("The only agent-run bootstrap is campaign-manager's",),
    ("skills.claude.world_planner", "SKILL.md"): ("The only agent-run bootstrap is",),
    ("skills.codex.campaign_manager", "SKILL.md"): (
        "## Create a worktree",
        "a fresh linked worktree you created in this session at the developer's request",
        "The developer runs bootstrap in all other cases",
        "Report any tracked skill-copy changes",
    ),
    ("skills.codex.world_manager", "SKILL.md"): ("The only agent-run bootstrap is campaign-manager's",),
    ("skills.codex.world_planner", "SKILL.md"): ("The only agent-run bootstrap is",),
    ("skills.claude.wanderer", "SKILL.md"): (
        "is the fresh-worktree exception",
        "scratch, test or temporary directories",
    ),
    ("skills.codex.wanderer", "SKILL.md"): (
        "is the fresh-worktree exception",
        "scratch, test or temporary directories",
    ),
    ("docs", "wanderer-guide.md"): (
        "is the fresh-worktree exception",
        "scratch, test or temporary directories",
    ),
    ("docs", "planning-workflow.md"): (
        "an assistant may run it in a fresh linked worktree it created in the current session",
        "never covers the primary checkout",
        "scratch, test or temporary directories",
        "repair of a missing or broken sourcebook",
        "redeployment of edited skill templates",
    ),
    ("docs", "development-workflow.md"): (
        "an assistant may run it in a fresh linked worktree it created in the current session",
        "never covers the primary checkout",
        "scratch, test or temporary directories",
        "repair of a missing or broken sourcebook",
        "redeployment of edited skill templates",
    ),
    ("docs", "branching-guide.md"): (
        "### Create a worktree",
        "**Bootstrap exception (Claude Code and Codex).**",
        "**Codex.** Bootstrap registers CAC and the patch guard",
        "scratch, test or temporary directories",
    ),
}


@pytest.mark.parametrize(("package", "filename"), sorted(_WORKTREE_BOOTSTRAP_EXCEPTION))
def test_worktree_bootstrap_exception_is_stated(package, filename):
    body = " ".join(templates.load(package, filename).split())
    for phrase in _WORKTREE_BOOTSTRAP_EXCEPTION[(package, filename)]:
        assert phrase in body, (package, filename, phrase)


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_world_planner_triages_quests_and_campaign_manager_never_captures_them(flavor):
    planner = templates.load(f"skills.{flavor}.world_planner", "SKILL.md")
    for tool in ("quest_list", "quest_get", "quest_promote", "quest_dismiss", "quest_reopen", "quest_renumber"):
        assert f"{tool}(" in planner, (flavor, tool)
    assert "quest_archive(" in planner
    assert "3. Triage every open rumor and quest" in planner
    campaign = templates.load(f"skills.{flavor}.campaign_manager", "SKILL.md")
    assert "quest_create" not in campaign
    assert "never as quests" in campaign
    wanderer = templates.load(f"skills.{flavor}.wanderer", "SKILL.md")
    assert "quest_create(" in wanderer


def _flat(body: str) -> str:
    return " ".join(body.split())


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_wanderer_skill_states_authorization_and_run_guardrails(flavor):
    body = _flat(templates.load(f"skills.{flavor}.wanderer", "SKILL.md"))
    for phrase in (
        "## Set up a wanderer worktree",
        "## Run a wanderer",
        "Invoking this skill authorizes nothing by itself",
        "Never merge a pull request, never force-push",
        "never run cac bootstrap init during a run",
        "No standing authorization lives on the wanderer record",
        "never restore the sourcebook",
        "Changes Allowed does not explicitly say persists",
        "If any other untracked or modified file remains, log it on the travel and stop",
        "no git clean",
        'object_type="quest", include_archived=True',
        "only with new evidence",
        "run_log is the travel's name",
        "never drive a run from the main checkout",
    ):
        assert phrase in body, (flavor, phrase)
    assert "rumor_create" not in body and "ruling_create" not in body


def test_wanderer_claude_flavor_pre_approves_only_what_a_run_needs():
    skill = frontmatter.loads(templates.load("skills.claude.wanderer", "SKILL.md"))
    allowed = {entry.strip() for entry in skill["allowed-tools"].split(",")}
    assert "Bash(cac *)" not in allowed
    assert "Bash(git merge *)" not in allowed
    assert "Bash(git merge origin/*)" not in allowed
    assert "Bash(git clean *)" not in allowed
    assert {
        "Bash(git merge --ff-only origin/*)",
        "Bash(git rev-list *)",
        "Bash(git push *)",
        "Bash(cac travel *)",
        "Bash(cac docs get *)",
    } <= allowed
    assert not any(entry.startswith("Bash(cac bootstrap") for entry in allowed)


def test_wanderer_guide_owns_the_procedure_the_skills_mirror():
    guide = _flat(docs.read_doc("wanderer-guide"))
    for phrase in (
        "## Set up a wanderer worktree",
        "## Run a wanderer",
        "## Stop conditions",
        "Invoking the wanderer skill authorizes nothing by itself",
        "never restore the sourcebook",
        "Never delete files to get a clean tree",
        "Quest numbering has its primary home in the Planning Workflow's numbering rules",
        "planning's triage still never merges similar quests",
        "never relax the campaign workflow's review and approval gates",
    ):
        assert phrase in guide, phrase
    for name in ("planning-workflow", "development-workflow"):
        assert (
            'The Wanderer Guide (`docs_get("wanderer-guide")` / `cac docs get wanderer-guide`) owns that procedure'
            in _flat(docs.read_doc(name))
        ), name


_OPEN_PR_CHECK = "gh pr list --head wanderer-NAME --state open --json number"
_DEFINITIONS_RULE = (
    "Wanderer records are created, changed, enabled, disabled or deleted through world-manager in a planning "
    "session or a campaign encounter, never during a wanderer run, except that a run replaces the wanderer's "
    "memory. The Wanderer Guide owns how those changes and "
    "a wanderer's pull requests (merged with a merge commit) integrate."
)
_COLLISION_RULE = (
    "A pull request integrated from a wanderer's branch carries only its travel, its quests, the wanderer's memory "
    "and paths its Changes "
    "Allowed section declares persistent. Travel names never collide; its quest numbers can collide with another "
    "wanderer branch's or with numbers planning assigned while renumbering, and are renumbered on planning; and it "
    "never writes campaign, encounter or boss records, so the ownership and encounter-number checks are unaffected."
)
_RENUMBERING_COLLISION = "or with numbers planning assigned while renumbering"


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_wanderer_skill_states_integration_rules(flavor):
    body = _flat(templates.load(f"skills.{flavor}.wanderer", "SKILL.md"))
    for phrase in (
        _OPEN_PR_CHECK,
        "[] means none is open; a non-empty array means a previous run's pull request is still open",
        "a pull request from a previous run of this wanderer is still open",
        "If the check cannot be made (no gh, not signed in, or any other failure)",
        "merged with a merge commit, never squashed or rebased",
        "never rebase or reset your branch",
        (
            "through the world-manager skill, in a developer-confirmed planning session or a campaign encounter, "
            "never during a run"
        ),
        "recovery (resetting the branch and force-pushing or deleting the remote branch) is developer-run",
        "## Branch and integration",
    ):
        assert phrase in body, (flavor, phrase)


_FETCH = "git fetch origin BRANCH"
_LEFTOVER_CHECK = "git rev-list --count origin/BRANCH..HEAD"
_SYNCHRONIZE = "git merge --ff-only origin/BRANCH"
# One recognizable phrase per stop condition, in the order all three texts list them.
_STOP_CONDITIONS = (
    ("the wanderer is missing or disabled", "wanderer_get"),
    ("not rooted in the wanderer's worktree", "git rev-parse --show-toplevel and git status"),
    ("a pull request from a previous run of this wanderer is still open", "gh pr list prints a non-empty array"),
    ("the sourcebook is missing or broken", "world_get or cac index rebuild fails"),
    ("the merge target cannot be fetched", "git fetch fails"),
    ("the branch has commits the merge target lacks", "git rev-list --count fails or prints anything but 0"),
    ("the synchronization is refused or fails", "git merge --ff-only exits with an error"),
    ("a change, tool or path outside Changes Allowed", "compare each step with the definition"),
    ("untracked or modified files remain after cleanup", "git status"),
    ("pushing or opening the pull request fails", "git push or gh pr create exits with an error"),
    ("to merge, force-push, or delete the worktree or a branch", "fast-forward synchronization (run step 2) is not"),
)


def _wanderer_texts() -> dict[str, str]:
    """The guide and both skill flavors, without the backticks only the guide uses."""
    return {
        "guide": docs.read_doc("wanderer-guide").replace("`", ""),
        "claude": templates.load("skills.claude.wanderer", "SKILL.md"),
        "codex": templates.load("skills.codex.wanderer", "SKILL.md"),
    }


def _stop_conditions(body: str) -> list[str]:
    section = body.split("\n## Stop conditions\n", 1)[1].split("\n## ", 1)[0]
    return [_flat(item) for item in section.split("\n- ")[1:]]


def test_wanderer_guide_and_skills_list_the_same_stop_conditions():
    stops = {name: _stop_conditions(body) for name, body in _wanderer_texts().items()}
    assert stops["claude"] == stops["codex"]
    for name, conditions in stops.items():
        assert len(conditions) == len(_STOP_CONDITIONS), name
        for condition, (phrase, signal) in zip(conditions, _STOP_CONDITIONS, strict=True):
            assert phrase in condition, (name, phrase)
            assert signal in condition, (name, signal)


def test_wanderer_guide_and_skills_check_for_leftover_commits_before_synchronizing():
    for name, body in _wanderer_texts().items():
        run = _flat(body.split("\n## Run a wanderer\n", 1)[1].split("\n## ", 1)[0])
        assert run.index(_FETCH) < run.index(_LEFTOVER_CHECK) < run.index(_SYNCHRONIZE), name
        assert run.index(_SYNCHRONIZE) < run.index("travel_start("), name
        assert "Continue only if it prints 0. Any other number, or an error," in run, name
        assert "stop before starting a travel and report the commits" in run, name
        assert "git merge origin/" not in body and "git merge --abort" not in body, name


class _WandererRepo:
    """A wanderer branch in a clone of a throwaway remote, isolated from the user's Git configuration."""

    def __init__(self, tmp_path):
        config = tmp_path / "gitconfig"
        config.write_text("[user]\n\tname = Test\n\temail = test@example.invalid\n", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env |= {"GIT_CONFIG_GLOBAL": str(config), "GIT_CONFIG_NOSYSTEM": "1"}
        self.path = tmp_path
        self.git("init", "-q", "--bare", "-b", "main", "remote.git")
        self.git("init", "-q", "-b", "main", "work")
        self.path = tmp_path / "work"
        self.git("remote", "add", "origin", "../remote.git")
        self.commit("base")
        self.git("push", "-q", "origin", "main")
        self.git("switch", "-q", "-c", "wanderer-x")

    def run(self, *args):
        return subprocess.run(["git", *args], check=False, cwd=self.path, env=self.env, capture_output=True, text=True)

    def git(self, *args):
        result = self.run(*args)
        assert result.returncode == 0, (args, result.stderr)
        return result.stdout.strip()

    def commit(self, name):
        (self.path / name).write_text(name, encoding="utf-8")
        self.git("add", name)
        self.git("commit", "-q", "-m", name)

    def integrate(self, *commands):
        """Run commands on main and publish it, as a developer would between runs."""
        self.git("switch", "-q", "main")
        for command in commands:
            self.git(*command)
        self.commit("later")
        self.git("push", "-q", "origin", "main")
        self.git("switch", "-q", "wanderer-x")

    def documented(self, command):
        """Run a command exactly as the guide and skills state it."""
        return self.run(*command.replace("BRANCH", "main").split()[1:])


@pytest.mark.parametrize(
    ("leftover", "integration", "count"),
    [
        pytest.param(False, None, "0", id="up-to-date"),
        pytest.param(False, [], "0", id="behind"),
        pytest.param(False, [("config", "merge.ff", "false")], "0", id="behind-with-merge-ff-false"),
        pytest.param(True, [("merge", "-q", "--no-ff", "-m", "pr", "wanderer-x")], "0", id="merge-commit"),
        pytest.param(True, None, "1", id="leftover-target-unmoved"),
        pytest.param(True, [], "1", id="leftover-target-moved"),
        pytest.param(
            True, [("merge", "-q", "--squash", "wanderer-x"), ("commit", "-q", "-m", "pr")], "1", id="squashed"
        ),
        pytest.param(
            True,
            [("commit", "-q", "--allow-empty", "-m", "other"), ("cherry-pick", "wanderer-x")],
            "1",
            id="rebased",
        ),
    ],
)
def test_documented_leftover_check_detects_unintegrated_commits(tmp_path, leftover, integration, count):
    repo = _WandererRepo(tmp_path)
    if leftover:
        repo.commit("quest")
    if integration is not None:
        repo.integrate(*integration)

    assert repo.documented(_FETCH).returncode == 0
    check = repo.documented(_LEFTOVER_CHECK)
    assert (check.returncode, check.stdout.strip()) == (0, count)
    if count == "0":
        assert repo.documented(_SYNCHRONIZE).returncode == 0
        assert repo.git("rev-parse", "HEAD") == repo.git("rev-parse", "origin/main")


def _wanderer_allowed_tools() -> list[str]:
    skill = frontmatter.loads(templates.load("skills.claude.wanderer", "SKILL.md"))
    return [entry.strip() for entry in skill["allowed-tools"].split(",")]


def test_wanderer_guide_lists_exactly_the_commands_the_claude_skill_pre_approves():
    section = docs.read_doc("wanderer-guide").split("**Pre-approved commands (Claude Code).**", 1)[1]
    # Only the bulleted list: the prose after it names commands that still prompt.
    bullets = _flat(section.split("\n\n", 2)[1])
    listed = re.findall(r"`((?:cac|git|gh) [^`]+)`", bullets)
    allowed = _wanderer_allowed_tools()
    commands = [entry.removeprefix("Bash(").removesuffix(")") for entry in allowed if entry.startswith("Bash(")]
    assert sorted(listed) == sorted(commands)
    assert [entry for entry in allowed if not entry.startswith("Bash(")] == ["mcp__crypts-and-commits"]
    assert "The `crypts-and-commits` MCP server as a whole" in bullets
    assert "`gh pr list *`, a read-only check, and `gh pr create *`, which opens the run's pull request" in bullets


def test_wanderer_runs_only_list_read_and_create_quests():
    patterns = [entry.removeprefix("Bash(").removesuffix(")") for entry in _wanderer_allowed_tools()]
    pre_approved = {
        name
        for name in get_command(app).commands["quest"].commands
        if any(fnmatch.fnmatchcase(f"cac quest {name} q001", pattern) for pattern in patterns)
    }
    assert pre_approved == {"list", "get", "create"}
    for name, body in _wanderer_texts().items():
        assert (
            "A run only lists, reads and creates quests. It never updates, promotes, dismisses, reopens, renumbers "
            "or archives one: triage belongs to planning."
        ) in _flat(body), name


def test_phase_guides_describe_wanderer_changes_and_rumor_capture_as_the_wanderer_guide_does():
    for name in ("planning-workflow", "development-workflow"):
        body = _flat(docs.read_doc(name))
        assert (
            "It makes only the lasting changes its Changes Allowed section declares, if any, apart from replacing its "
            "own memory."
        ) in body, name
        assert "Any skill except the wanderer skill captures rumors" in body, name
        assert "instead of changing code" not in body, name


def test_no_packaged_text_lets_any_skill_capture_rumors_without_excepting_wanderers():
    unqualified = re.compile(r"any skill (?:can |may )?captur", re.IGNORECASE)
    paths = sorted(Path(templates.__file__).parent.rglob("*.md"))
    assert {"planning-workflow.md", "SKILL.md"} <= {path.name for path in paths}
    for path in paths:
        assert not unqualified.search(_flat(path.read_text(encoding="utf-8"))), path


def test_wanderer_guide_owns_the_integration_model():
    guide = _flat(docs.read_doc("wanderer-guide"))
    for phrase in (
        "## Branch and integration",
        "### Branch model",
        "### Merge commits only",
        "### Where definitions change",
        "### One pull request per run",
        "### Alongside an open campaign",
        _OPEN_PR_CHECK.replace("gh pr", "`gh pr") + "`",
        "a pull request from a previous run of this wanderer is still open",
        "then force-push it or delete `origin/wanderer-NAME`",
        "A run never performs this recovery itself",
        "A run detects this before synchronizing",
        "integrate them through their own pull request with a merge commit",
        "The second check needs only Git and always applies",
        'mirrors "Collision checks" in the Planning Workflow, its primary home',
        "through the world-manager skill",
    ):
        assert phrase in guide, phrase


def test_phase_guides_share_wanderer_definition_and_collision_rules():
    for name in ("planning-workflow", "development-workflow"):
        body = _flat(docs.read_doc(name))
        assert _DEFINITIONS_RULE in body, name
        assert _COLLISION_RULE in body, name
        assert "- **world-manager** owns static context: the world, lore, regions, wanderer definitions" in body


def test_every_collision_statement_names_planning_renumbering():
    texts = {**_wanderer_texts(), "branching-guide": docs.read_doc("branching-guide")}
    for name, body in texts.items():
        flat = _flat(body)
        assert "Quest numbers can collide with" in flat, name
        assert _RENUMBERING_COLLISION in flat, name
        assert "collide only with" not in flat, name


def test_wanderer_setup_checks_the_definition_before_bootstrapping():
    for name, body in _wanderer_texts().items():
        steps = _flat(body.split("\n## Set up a wanderer worktree\n", 1)[1].split("\nRunning cac bootstrap init", 1)[0])
        check = steps.index("run cac wanderer get NAME from the worktree's root")
        assert steps.index("git worktree add -b wanderer-NAME PATH BASE") < check, name
        assert check < steps.index("cac bootstrap init"), name
        for phrase in (
            "If the command fails, stop before bootstrapping",
            "the commit the worktree was cut from lacks the definition",
            "update the local merge target if it is already integrated",
            "Never delete them yourself",
            "Report any other error as it is",
            "Enabling reaches the worktree only through the merge target",
        ):
            assert phrase in steps, (name, phrase)


def test_wanderer_runs_show_side_observations_to_the_developer():
    for name, body in _wanderer_texts().items():
        run = body.replace("**", "").split("\n## Run a wanderer\n", 1)[1].split("\n## ", 1)[0]
        work = _flat(run.split("\n5. Work", 1)[1].split("\n6. ", 1)[0])
        publish = _flat(run.split("\n9. Publish", 1)[1].split("\n10. ", 1)[0])
        report = _flat(run.split("\n10. Report", 1)[1])
        assert "side observations with" in work, name
        assert "the quests, the new memory and any side observations" in publish, name
        assert "side observations" in report, name
        assert "The developer decides whether a side observation becomes a rumor" in report, name
        assert "never offer one as a quest to get it noticed" in report, name


def test_go_deeper_step_routes_to_the_wanderer_guide():
    for name in ("planning-workflow", "development-workflow"):
        step = docs.read_doc(name).split("4. **Go deeper**", 1)[1].split("\n\n", 1)[0]
        assert "the Wanderer Guide for setting up and running wanderers" in _flat(step), name
    for flavor in ("claude", "codex"):
        body = templates.load(f"skills.{flavor}.world_manager", "SKILL.md")
        step = body.split("4. **Go deeper**", 1)[1].split("\n", 1)[0]
        assert "`wanderer-guide` for setting up and running wanderers" in step, flavor


def test_phase_guides_name_the_rules_they_point_to():
    for name in ("planning-workflow", "development-workflow"):
        body = _flat(docs.read_doc(name))
        assert "locks above" not in body and "gates above" not in body, name
        assert "it never relaxes the campaign workflow's review and approval gates" in body, name
    assert 'the membership rules in "Promotion and campaign coupling" still apply' in _flat(
        docs.read_doc("planning-workflow")
    )


def test_branching_guide_names_the_wanderer_branch_role():
    guide = docs.read_doc("branching-guide")
    row = next(line for line in guide.splitlines() if line.startswith("| wanderer-NAME |"))
    assert 'docs_get("wanderer-guide")' in row
    assert "merge commits only" in row
    assert "Travel names never collide" in _flat(guide)


@pytest.mark.parametrize("flavor", ["claude", "codex"])
def test_world_manager_owns_wanderer_records(flavor):
    body = templates.load(f"skills.{flavor}.world_manager", "SKILL.md")
    section = body.split("## Wanderers", 1)[1].split("\n## ", 1)[0]
    for tool in (
        "wanderer_list",
        "wanderer_get",
        "wanderer_create",
        "wanderer_update",
        "wanderer_enable",
        "wanderer_disable",
        "wanderer_assign_region",
        "wanderer_unassign_region",
        "wanderer_set_memory",
        "wanderer_delete",
    ):
        assert f"{tool}(" in section, (flavor, tool)
    assert "never during a wanderer run" in _flat(section)
    assert "planning session or a campaign encounter" in _flat(section)


@pytest.mark.parametrize("flavor", ["claude", "codex"])
@pytest.mark.parametrize("skill", ["world_planner", "campaign_manager"])
def test_planning_and_campaign_skills_route_wanderer_definitions_to_world_manager(flavor, skill):
    body = _flat(templates.load(f"skills.{flavor}.{skill}", "SKILL.md"))
    assert "Wanderer definitions (create, edit, enable, disable, delete, regions) change through world-manager" in body
    assert "never during a wanderer run" in body
    assert "wanderer_create" not in body


def _run_steps(body: str) -> dict[int, str]:
    run = body.replace("**", "").split("\n## Run a wanderer\n", 1)[1].split("\n## ", 1)[0]
    parts = re.split(r"(?m)^(\d+)\. ", run)
    return {int(number): _flat(text) for number, text in zip(parts[1::2], parts[2::2], strict=True)}


def test_wanderer_runs_read_the_memory_first_and_replace_it_before_the_final_entry():
    for name, body in _wanderer_texts().items():
        steps = _run_steps(body)
        assert "shows the wanderer's memory, if it has one: read it as notes from the previous run" in steps[3], name
        assert "permits, apart from the wanderer's memory (step 8)" in steps[5], name
        assert "which holds the travel, the quests and the wanderer's memory" in steps[7], name
        assert "wanderer_set_memory(name, memory) / cac wanderer set-memory NAME --body TEXT" in steps[8], name
        assert "A run that stops before this step leaves the memory unchanged" in steps[8], name
        assert steps[8].index("wanderer_set_memory(") < steps[8].index("final travel entry"), name
        assert "the new memory" in steps[9], name
        assert "the new memory" in steps[10], name


def test_wanderer_memory_is_notes_and_always_allowed():
    for name, body in _wanderer_texts().items():
        section = _flat(body.replace("**", "").split("\n## Memory between runs\n", 1)[1].split("\n## ", 1)[0])
        for phrase in (
            "at most 1,000 characters",
            "what to try next, known dead ends and what was covered recently",
            "Findings belong in quests, and the full history in travels",
            "the memory never widens what the definition allows",
            "Where the two disagree, follow the definition",
            "not part of the definition",
            "may replace the wanderer's memory even when Changes Allowed or Tools and Techniques Allowed does not mention",
            "or when the definition says that only the travel and quests persist",
            "nothing else in the record",
            "Replacing discards the old text",
        ):
            assert phrase.lower() in section.lower(), (name, phrase)


def test_every_rule_that_would_forbid_the_memory_names_the_exception():
    for name, body in _wanderer_texts().items():
        flat = _flat(body)
        assert "offer quests, replace the wanderer's memory, make the changes" in flat, name
        assert "or Tools and Techniques Allowed, except to replace the wanderer's memory. No standing" in flat, name
        stop = next(item for item in _stop_conditions(body) if "outside Changes Allowed" in _flat(item))
        assert "replacing the wanderer's memory is always allowed" in _flat(stop), name
        assert "carries only its travel, its quests, the wanderer's memory and" in flat, name
    guide = _flat(docs.read_doc("wanderer-guide"))
    assert "nothing persists apart from the run's travel, its quests and the wanderer's memory" in guide
    assert "never edits a wanderer record except to replace the wanderer's memory" in guide
    assert "A run never changes wanderer records, except to replace the wanderer's memory" in guide
    for flavor in ("claude", "codex"):
        skill = _flat(templates.load(f"skills.{flavor}.wanderer", "SKILL.md"))
        assert "never during a run, except that a run replaces the wanderer's memory" in skill, flavor
        assert "or wanderer records during a run, except to replace the wanderer's memory" in skill, flavor
        manager = _flat(templates.load(f"skills.{flavor}.world_manager", "SKILL.md"))
        assert "never during a wanderer run, except that a run replaces the wanderer's memory" in manager, flavor
    branching = docs.read_doc("branching-guide")
    row = next(line for line in branching.splitlines() if line.startswith("| wanderer-NAME |"))
    assert "travels, quests, memory and declared persistent changes" in row
    assert "carries only the run's travel, its quests, the wanderer's memory and paths" in _flat(branching)


def test_memory_conflicts_are_avoided_by_order_and_resolved_by_the_developer():
    guide = docs.read_doc("wanderer-guide")
    section = _flat(guide.split("\n### Memory conflicts\n", 1)[1])
    assert "integrate a wanderer's open pull request before changing its record" in section
    assert "the developer resolves it; a run never does" in section
    assert "Never edit the record's text to combine the two versions" in section
    steps = ("Copy the run's memory", "whole version of the wanderer's record", "`cac index rebuild`", "Set the copied")
    assert [section.index(step) for step in steps] == sorted(section.index(step) for step in steps)
    changing = _flat(guide.split("\n### Where definitions change\n", 1)[1].split("\n### ", 1)[0])
    assert "integrate a wanderer's open pull request before changing its record" in changing
    for flavor in ("claude", "codex"):
        manager = _flat(templates.load(f"skills.{flavor}.world_manager", "SKILL.md"))
        assert "Integrate a wanderer's open pull request before changing its record" in manager, flavor
        assert "Memory conflicts" in manager, flavor
        skill = _flat(templates.load(f"skills.{flavor}.wanderer", "SKILL.md"))
        assert "Never resolve a merge conflict on the wanderer's record" in skill, flavor


def test_wanderer_runs_only_read_records_and_set_the_memory():
    patterns = [entry.removeprefix("Bash(").removesuffix(")") for entry in _wanderer_allowed_tools()]
    pre_approved = {
        name
        for name in get_command(app).commands["wanderer"].commands
        if any(fnmatch.fnmatchcase(f"cac wanderer {name} w", pattern) for pattern in patterns)
    }
    assert pre_approved == {"get", "set-memory"}
