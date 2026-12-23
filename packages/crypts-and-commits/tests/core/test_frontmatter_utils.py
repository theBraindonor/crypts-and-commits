import re
import sqlite3
from collections.abc import Callable
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

import frontmatter
import pytest
from cac.core import (
    boss,
    campaign,
    encounter,
    frontmatter_utils,
    lore,
    quest,
    region,
    ruling,
    rumor,
    search_index,
    travel,
    wanderer,
    world,
)
from cac.core.config import SEARCH_INDEX_FTS_TABLE, SUMMARY_MAX_LENGTH
from cac.core.frontmatter_utils import (
    SUMMARY_ABSENT_MESSAGE,
    SummaryTooLongError,
    append_log_entry,
    normalize_line_endings,
    set_summary_attribute,
    summary_or_placeholder,
    toggle_list_attribute,
)


def test_toggle_list_attribute_adds_value() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    toggle_list_attribute(post, "items", add="alpha")

    assert post["items"] == ["alpha"]


def test_toggle_list_attribute_is_idempotent_on_add() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    toggle_list_attribute(post, "items", add="alpha")
    toggle_list_attribute(post, "items", add="alpha")

    assert post["items"] == ["alpha"]


def test_toggle_list_attribute_removes_value() -> None:
    post = frontmatter.loads("---\nname: test\nitems:\n  - alpha\n  - beta\n---\n\nBody.")

    toggle_list_attribute(post, "items", remove="alpha")

    assert post["items"] == ["beta"]


def test_toggle_list_attribute_remove_missing_value_is_noop() -> None:
    post = frontmatter.loads("---\nname: test\nitems:\n  - beta\n---\n\nBody.")

    toggle_list_attribute(post, "items", remove="alpha")

    assert post["items"] == ["beta"]


def test_toggle_list_attribute_sorts_result() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    toggle_list_attribute(post, "items", add="zeta")
    toggle_list_attribute(post, "items", add="alpha")

    assert post["items"] == ["alpha", "zeta"]


def test_set_summary_attribute_stores_value() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    set_summary_attribute(post, "A brief routing signal.")

    assert post["summary"] == "A brief routing signal."


def test_set_summary_attribute_accepts_value_at_cap() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    set_summary_attribute(post, "x" * SUMMARY_MAX_LENGTH)

    assert post["summary"] == "x" * SUMMARY_MAX_LENGTH


def test_set_summary_attribute_rejects_value_over_cap() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    with pytest.raises(SummaryTooLongError):
        set_summary_attribute(post, "x" * (SUMMARY_MAX_LENGTH + 1))


def test_summary_or_placeholder_returns_stored_value() -> None:
    post = frontmatter.loads("---\nname: test\nsummary: Stored summary.\n---\n\nBody.")

    assert summary_or_placeholder(post) == "Stored summary."


def test_summary_or_placeholder_returns_message_when_absent() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    assert summary_or_placeholder(post) == SUMMARY_ABSENT_MESSAGE


def test_summary_or_placeholder_returns_message_when_empty() -> None:
    post = frontmatter.loads('---\nname: test\nsummary: ""\n---\n\nBody.')

    assert summary_or_placeholder(post) == SUMMARY_ABSENT_MESSAGE


_FIXED_TIME = datetime(2026, 7, 23, 18, 4, 12, tzinfo=UTC)


def _freeze_time(monkeypatch: pytest.MonkeyPatch, when: datetime = _FIXED_TIME) -> None:
    monkeypatch.setattr(frontmatter_utils, "utcnow", lambda: when)


def test_append_log_entry_creates_section_on_first_call(monkeypatch: pytest.MonkeyPatch) -> None:
    _freeze_time(monkeypatch)
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    append_log_entry(post, section="Log", heading="Review", message="Looks good.", user="John Hoff")

    assert post.content == "Body.\n\n## Log\n\n### Review - 2026-07-23T18:04:12Z - John Hoff\n\nLooks good.\n"


def test_append_log_entry_appends_under_existing_section(monkeypatch: pytest.MonkeyPatch) -> None:
    _freeze_time(monkeypatch)
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    append_log_entry(post, section="Log", heading="Review", message="Looks good.", user="John Hoff")
    append_log_entry(post, section="Log", heading="Opened", message="Go ahead.", user="John Hoff")

    assert post.content.count("## Log") == 1
    assert "### Review" in post.content
    assert "### Opened" in post.content
    assert post.content.index("### Review") < post.content.index("### Opened")


def test_append_log_entry_strips_message_whitespace(monkeypatch: pytest.MonkeyPatch) -> None:
    _freeze_time(monkeypatch)
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    append_log_entry(post, section="Log", heading="Review", message="  Looks good.  \n", user="John Hoff")

    assert post.content == "Body.\n\n## Log\n\n### Review - 2026-07-23T18:04:12Z - John Hoff\n\nLooks good.\n"


def test_append_log_entry_includes_user() -> None:
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    append_log_entry(post, section="Log", heading="Review", message="Looks good.", user="Jane Doe")

    assert "- Jane Doe" in post.content


def test_append_log_entry_uses_real_utc_timestamp_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    # The tree-wide default identity fixture mocks frontmatter_utils.utcnow to a
    # fixed time, so this test (which checks the real, unmocked default) must
    # undo it explicitly.
    monkeypatch.setattr(frontmatter_utils, "utcnow", lambda: datetime.now(UTC))
    post = frontmatter.loads("---\nname: test\n---\n\nBody.")

    append_log_entry(post, section="Log", heading="Review", message="Looks good.", user="John Hoff")

    match = re.search(r"### Review - (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) - John Hoff", post.content)
    assert match is not None
    parsed = datetime.strptime(match.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    assert abs((datetime.now(UTC) - parsed).total_seconds()) < 60


_LINES = "# Title\n\n- one\n- two\n\nLast line."


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a\r\nb\r\n", "a\nb\n"),
        ("a\rb\r", "a\nb\n"),
        ("a\r\n\r\nb\r\rc\nd", "a\n\nb\n\nc\nd"),
        ("a\n\nb\n", "a\n\nb\n"),
        ("", ""),
    ],
)
def test_normalize_line_endings(text: str, expected: str) -> None:
    assert normalize_line_endings(text) == expected


@pytest.mark.parametrize("ending", ["\r\n", "\r"])
def test_write_post_stores_the_same_bytes_for_every_line_ending(tmp_path: Path, ending: str) -> None:
    path = region.create_region(tmp_path, "backend", _LINES, "Summary.")
    plain = path.read_bytes()

    region.update_region(tmp_path, "backend", _LINES.replace("\n", ending), "Summary.")

    assert path.read_bytes() == plain
    assert region.read_region(tmp_path, "backend").body == _LINES


def _indexed_text(root: Path, name: str) -> str:
    with closing(sqlite3.connect(search_index.search_index_db_path(root))) as connection:
        rows = connection.execute(f"SELECT body FROM {SEARCH_INDEX_FTS_TABLE} WHERE name = ?", (name,)).fetchall()
    assert len(rows) == 1
    return rows[0][0]


@pytest.mark.parametrize("ending", ["\r\n", "\r"])
def test_write_post_indexes_the_body_as_it_is_stored(tmp_path: Path, ending: str) -> None:
    world.initialize_world(tmp_path)
    search_index.rebuild_index(tmp_path)

    region.create_region(tmp_path, "backend", _LINES.replace("\n", ending), "Summary.")

    indexed = _indexed_text(tmp_path, "backend")
    assert "\r" not in indexed
    search_index.rebuild_index(tmp_path)
    assert _indexed_text(tmp_path, "backend") == indexed


def test_write_post_leaves_frontmatter_values_unchanged(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", _LINES, "One.\r\nTwo.")

    assert region.read_summary(tmp_path, "backend") == "One.\r\nTwo."


@pytest.mark.parametrize("ending", ["\r\n", "\r"])
def test_log_messages_store_the_same_bytes_for_every_line_ending(tmp_path: Path, ending: str) -> None:
    stored = []
    for name, message in (("plain", _LINES), ("other", _LINES.replace("\n", ending))):
        root = tmp_path / name
        path = campaign.create_campaign(root, "work", "Tactics.")
        campaign.open_campaign(root, "work")
        campaign.complete_campaign(root, "work", message)
        stored.append(path.read_bytes())

    assert stored[0] == stored[1]
    assert _LINES in campaign.read_campaign(tmp_path / "other", "work").body


def _available_boss(root: Path) -> None:
    boss.create_boss(root, "b001-goal", "Goal.", "Summary.")
    boss.make_available(root, "b001-goal")


def _world(root: Path, body: str) -> str:
    world.update_body(root, body)
    return world.read_world(root).body


def _lore(root: Path, body: str) -> str:
    lore.create_lore(root, "rule", body, "Summary.")
    return lore.read_lore(root, "rule").body


def _region(root: Path, body: str) -> str:
    region.create_region(root, "backend", body, "Summary.")
    return region.read_region(root, "backend").body


def _boss(root: Path, body: str) -> str:
    boss.create_boss(root, "b001-goal", body, "Summary.")
    return boss.read_metadata(root, "b001-goal")[1]


def _recorded_boss(root: Path, body: str) -> str:
    boss.record_boss(root, "b001-goal", body, "Summary.", "planned", "Roadmap", "Captured.")
    return boss.read_metadata(root, "b001-goal")[1]


def _campaign(root: Path, body: str) -> str:
    campaign.create_campaign(root, "c001-work", body)
    return campaign.read_campaign(root, "c001-work").body


def _campaign_with_bosses(root: Path, body: str) -> str:
    _available_boss(root)
    campaign.create_campaign(root, "c001-work", body, ["b001-goal"])
    return campaign.read_campaign(root, "c001-work").body


def _assigned_campaign(root: Path, body: str) -> str:
    _available_boss(root)
    boss.assign_campaign(root, "b001-goal", "c001-work", body)
    return campaign.read_campaign(root, "c001-work").body


def _encounter(root: Path, body: str) -> str:
    campaign.create_campaign(root, "c001-work", "Tactics.")
    encounter.create_encounter(root, "c001-work", "e001-step", body)
    return encounter.read_encounter(root, "c001-work", "e001-step").body


def _rumor(root: Path, body: str) -> str:
    rumor.create_rumor(root, "r001-idea", body, "Summary.", "Origin.")
    return rumor.read_metadata(root, "r001-idea")[1]


def _quest(root: Path, body: str) -> str:
    quest.create_quest(root, "q001-gap", body, "Summary.", "Origin.")
    return quest.read_metadata(root, "q001-gap")[1]


def _ruling(root: Path, body: str) -> str:
    campaign.create_campaign(root, "c001-work", "Tactics.")
    campaign.open_campaign(root, "c001-work")
    ruling.create_ruling(root, "c001-e000-choice", body, "Summary.", "Origin.")
    return ruling.read_metadata(root, "c001-e000-choice")[1]


def _wanderer(root: Path, body: str) -> str:
    region.create_region(root, "backend", "Body.", "Summary.")
    wanderer.create_wanderer(root, "scout", body, "Summary.", ["backend"])
    return wanderer.read_wanderer(root, "scout").body


def _travel(root: Path, body: str) -> str:
    _wanderer(root, "Definition.")
    wanderer.set_enabled(root, "scout", True)
    name = travel.start_travel(root, "scout", "abcdef1")
    travel.log_progress(root, name, body)
    return travel.read_metadata(root, name)[1].split(" - John Hoff\n\n")[-1]


@pytest.mark.parametrize(
    "store",
    [
        _world,
        _lore,
        _region,
        _boss,
        _recorded_boss,
        _campaign,
        _campaign_with_bosses,
        _assigned_campaign,
        _encounter,
        _rumor,
        _quest,
        _ruling,
        _wanderer,
        _travel,
    ],
)
def test_every_record_type_keeps_the_lines_of_a_crlf_body(tmp_path: Path, store: Callable[[Path, str], str]) -> None:
    world.initialize_world(tmp_path)

    assert store(tmp_path, _LINES.replace("\n", "\r\n")) == _LINES
