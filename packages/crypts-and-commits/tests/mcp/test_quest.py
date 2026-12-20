import asyncio
import re

import pytest
from cac.core import boss, config, references, world
from cac.core import quest as quest_core
from cac.mcp import quest as api
from cac.mcp.instance import mcp

SHA1 = "0123456789abcdef0123456789abcdef01234567"
TOOLS = {
    "quest_list",
    "quest_get",
    "quest_create",
    "quest_update",
    "quest_promote",
    "quest_dismiss",
    "quest_reopen",
    "quest_archive",
    "quest_renumber",
}


@pytest.fixture(autouse=True)
def seed(tmp_path):
    world.initialize_world(tmp_path)


def test_exactly_nine_quest_tools_are_registered():
    names = {tool.name for tool in asyncio.run(mcp.list_tools())}
    assert {name for name in names if name.startswith("quest")} == TOOLS


def test_required_arguments_and_optional_run_details():
    with pytest.raises(TypeError):
        api.quest_create("q001-gap", "Body", "Summary")
    tools = {tool.name: tool for tool in asyncio.run(mcp.list_tools())}
    for name in ("quest_create", "quest_update"):
        schema = tools[name].input_schema
        assert set(schema["required"]) == {"name", "body", "summary", "origin"}
        assert {"wanderer", "run_commit", "run_log"} <= set(schema["properties"])
    assert set(tools["quest_dismiss"].input_schema["required"]) == {"name", "message"}
    assert set(tools["quest_reopen"].input_schema["required"]) == {"name", "message"}
    assert set(tools["quest_promote"].input_schema["required"]) == {"name", "boss"}
    assert set(tools["quest_renumber"].input_schema["required"]) == {"name", "new_name"}


def test_run_details_store_and_update_clears_omitted_ones():
    created = api.quest_create(
        "q001-gap", "Body", "Summary", "Nightly", wanderer="mutation-tester", run_commit=SHA1.upper(), run_log="log-7"
    )
    assert created["identity"] == {"canonical": "q001-gap", "short": "q001", "reason": None}
    meta = created["metadata"]
    assert (meta["wanderer"], meta["run_commit"], meta["run_log"]) == ("mutation-tester", SHA1, "log-7")
    updated = api.quest_update("q001", "New", "New summary", "Nightly", run_log="log-8")["metadata"]
    assert (updated["wanderer"], updated["run_commit"], updated["run_log"]) == (None, None, "log-8")
    with pytest.raises(ValueError, match="run commit"):
        api.quest_update("q001", "New", "New summary", "Nightly", run_commit="xyz")
    assert api.quest_get("q001")["metadata"]["run_log"] == "log-8"


def test_lifecycle_through_short_references(tmp_path):
    api.quest_create("q001-gap", "[evidence]", "Summary", "Nightly", wanderer="w")
    boss.create_boss(tmp_path, "b001-goal", "Goal", "Summary")
    promoted = api.quest_promote("q001", "b001", "Fits")
    assert promoted["metadata"]["status"] == "promoted" and promoted["metadata"]["boss"] == "b001-goal"
    reopened = api.quest_reopen("q001", "Not yet")["metadata"]
    assert reopened["status"] == "open" and reopened["boss"] is None and reopened["wanderer"] == "w"
    renumbered = api.quest_renumber("q001", "q002-gap")
    assert renumbered["identity"] == {"canonical": "q002-gap", "short": "q002", "reason": None}
    assert api.quest_dismiss("q002", "Out of scope")["metadata"]["resolution"] == "Out of scope"
    archived = api.quest_archive("q002")
    assert archived["metadata"]["archived"] is True
    assert api.quest_get("q002")["metadata"]["history"][-1]["action"] == "dismiss"
    assert api.quest_list(include_archived=True)["items"] == ["q002-gap"]


def test_list_pages_identities_and_filters_status(monkeypatch):
    for number in range(1, 31):
        api.quest_create(f"q{number:03d}-gap", "", "Summary", "Origin")
    api.quest_dismiss("q002", "No")
    assert api.quest_list(status="dismissed")["items"] == ["q002-gap"]
    with pytest.raises(ValueError, match="Unknown quest status"):
        api.quest_list(status="closed")
    monkeypatch.setattr(config, "RESPONSE_BUDGET", 900)
    names, cursor = [], None
    while True:
        page = api.quest_list(cursor)
        assert len(references.encoded(page)) <= 900
        assert len(page["items"]) == len(page["identities"])
        names.extend(page["items"])
        cursor = page["next_cursor"]
        if cursor is None:
            break
    assert names == [f"q{number:03d}-gap" for number in range(1, 31)]


def test_get_continues_long_bodies(tmp_path, monkeypatch):
    text = "[tool.ruff] 🐉\r\n" * 200
    api.quest_create("q001-gap", text, "Summary", "Origin")
    monkeypatch.setattr(config, "RESPONSE_BUDGET", 900)
    parts, cursor = [], None
    while True:
        page = api.quest_get("q001", cursor)
        assert len(references.encoded(page)) <= 900
        parts.append(page["body"])
        cursor = page.get("next_cursor")
        if cursor is None:
            break
    assert len(parts) > 1
    assert "".join(parts) == quest_core.read_metadata(tmp_path, "q001-gap")[1]


def test_invalid_inputs_raise_without_writes(tmp_path):
    with pytest.raises(ValueError):
        api.quest_create("q001-gap", "Body", "Summary", " ")
    with pytest.raises(ValueError, match="run commit"):
        api.quest_create("q001-gap", "Body", "Summary", "Origin", run_commit="abc")
    assert not quest_core.quest_dir(tmp_path).exists()
    with pytest.raises(FileNotFoundError):
        api.quest_get("q404")
    api.quest_create("q001-gap", "Body", "Summary", "Origin")
    with pytest.raises(FileNotFoundError):
        api.quest_promote("q001", "b404")
    assert api.quest_get("q001")["metadata"]["status"] == "open"


def test_quest_list_description_names_every_status():
    description = api.quest_list.__doc__ or ""
    missing = [s for s in config.QUEST_STATUSES if not re.search(rf"\b{re.escape(s)}\b", description)]
    assert missing == [], f"quest_list description omits statuses: {missing}"
