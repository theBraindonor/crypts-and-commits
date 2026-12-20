import json
import re

import pytest
from cac.cli.app import app
from cac.core import boss, config, quest, search_index, world
from cac.mcp import quest as api
from typer.testing import CliRunner

runner = CliRunner()
COMMANDS = ("list", "get", "create", "update", "promote", "dismiss", "reopen", "archive", "renumber")
SHA1 = "0123456789abcdef0123456789abcdef01234567"


@pytest.fixture(autouse=True)
def seed(tmp_path):
    world.initialize_world(tmp_path)


def invoke(*args, **kwargs):
    return runner.invoke(app, ["quest", *args], **kwargs)


def create(name="q001-gap", *extra):
    return invoke("create", name, "--body", "Body", "-s", "Summary", "-o", "Nightly", *extra)


def test_help_lists_exactly_the_nine_commands():
    result = invoke("--help")
    assert result.exit_code == 0
    listed = re.findall(r"^\W ([a-z]+)\s{2,}\S", result.output, re.MULTILINE)
    assert tuple(listed) == COMMANDS


def test_list_status_help_names_every_status():
    result = invoke("list", "--help", env={"COLUMNS": "200"})
    assert result.exit_code == 0
    missing = [s for s in config.QUEST_STATUSES if not re.search(rf"\b{re.escape(s)}\b", result.output)]
    assert missing == [], f"cac quest list --help omits statuses: {missing}"


def test_create_requires_summary_and_origin(tmp_path):
    assert invoke("create", "q001-gap", "--body", "Body", "-s", "Summary").exit_code != 0
    assert invoke("create", "q001-gap", "--body", "Body", "-o", "Origin").exit_code != 0
    assert not quest.quest_dir(tmp_path).exists()


def test_run_details_store_and_update_clears_omitted_ones(tmp_path):
    result = create("q001-gap", "-w", "mutation-tester", "--run-commit", SHA1.upper(), "--run-log", "log-7")
    assert result.exit_code == 0, result.output
    meta = quest.read_metadata(tmp_path, "q001-gap")[0]
    assert (meta["wanderer"], meta["run_commit"], meta["run_log"]) == ("mutation-tester", SHA1, "log-7")
    result = invoke("update", "q001", "--body", "New", "-s", "S", "-o", "O", "--run-log", "log-8")
    assert result.exit_code == 0, result.output
    meta = quest.read_metadata(tmp_path, "q001-gap")[0]
    assert (meta["wanderer"], meta["run_commit"], meta["run_log"]) == (None, None, "log-8")


def test_invalid_run_commit_exits_literally_without_writes(tmp_path):
    result = create("q001-gap", "--run-commit", "[nothex]")
    assert result.exit_code == 1
    assert "[nothex]" in result.output and "run commit" in result.output
    assert not quest.quest_dir(tmp_path).exists()


def test_create_reads_body_file_and_rejects_both_body_options(tmp_path):
    source = tmp_path / "quest body.md"
    source.write_text("From [file]", encoding="utf-8")
    assert invoke("create", "q001-gap", "--body-file", str(source), "-s", "S", "-o", "O").exit_code == 0
    assert quest.read_metadata(tmp_path, "q001-gap")[1] == "From [file]"
    both = invoke("create", "q002-gap", "--body", "B", "--body-file", str(source), "-s", "S", "-o", "O")
    assert both.exit_code != 0
    assert not (quest.quest_dir(tmp_path) / "q002-gap.md").exists()


def test_editor_fallback_uses_template_then_current_body(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr("cac.cli.quest.edit_markdown", lambda body: seen.append(body) or "Editor [content]")
    assert invoke("create", "q001-gap", "-s", "S", "-o", "O").exit_code == 0
    assert invoke("update", "q001", "-s", "S", "-o", "O").exit_code == 0
    assert seen == ["", "Editor [content]"]
    assert quest.read_metadata(tmp_path, "q001-gap")[1] == "Editor [content]"


def test_stored_text_with_brackets_prints_intact(tmp_path):
    text = "[tool.uv] [bold]literal[/bold]"
    result = invoke(
        "create", "q001-gap", "--body", text, "-s", f"S {text}", "-o", f"O {text}", "-w", f"W {text}", "--run-log", text
    )
    assert result.exit_code == 0, result.output
    boss.create_boss(tmp_path, "b001-goal", "Goal", "Summary")
    assert invoke("promote", "q001", "b001", "-m", f"M {text}").exit_code == 0
    shown = invoke("get", "q001")
    assert shown.exit_code == 0, shown.output
    for value in (text, f"S {text}", f"O {text}", f"W {text}", f"M {text}"):
        assert value in shown.output


def test_errors_exit_nonzero_and_print_literally():
    create()
    result = invoke("dismiss", "q001", "-m", " ")
    assert result.exit_code != 0 and "dismissal reason" in result.output
    result = invoke("list", "--status", "[closed]")
    assert result.exit_code != 0 and "[closed]" in result.output


def test_cli_and_mcp_return_the_same_record(tmp_path):
    assert create("q001-gap", "-w", "w", "--run-commit", SHA1).exit_code == 0
    shown = invoke("get", "q001")
    payload = api.quest_get("q001")
    for key in ("status", "origin", "wanderer", "run_commit", "run_log", "boss"):
        assert f"{key}: {payload['metadata'][key]}" in shown.output


def test_end_to_end_walkthrough(tmp_path):
    search_index.rebuild_index(tmp_path)
    assert create("q001-surviving-mutant", "-w", "mutation-tester").exit_code == 0
    assert create("q001-missing-invariant").exit_code == 0
    renumbered = invoke("renumber", "q001-missing-invariant", "q002-missing-invariant")
    assert renumbered.exit_code == 0, renumbered.output
    assert '"canonical":"q002-missing-invariant"' in renumbered.output

    boss.create_boss(tmp_path, "b001-tests", "Goal", "Tests")
    assert invoke("promote", "q001", "b001", "-m", "Fits the tests goal").exit_code == 0
    refused = invoke("renumber", "q001", "q009-surviving-mutant")
    assert refused.exit_code != 0 and "settled" in refused.output

    assert invoke("dismiss", "q002", "-m", "Duplicate").exit_code == 0
    assert invoke("reopen", "q002", "-m", "Separate").exit_code == 0
    assert invoke("dismiss", "q002", "-m", "Not needed").exit_code == 0
    assert invoke("archive", "q002").exit_code == 0

    assert json.loads(invoke("list", "--status", "promoted").output.splitlines()[0])["identities"][0]["short"] == "q001"
    assert "q002-missing-invariant" in invoke("list", "--include-archived", "--status", "dismissed").output

    found = runner.invoke(app, ["index", "search", "mutation-tester", "--type", "quest"])
    assert found.exit_code == 0, found.output
    assert "q001-surviving-mutant" in found.output
    assert search_index.status(tmp_path)["freshness"] == "fresh"
