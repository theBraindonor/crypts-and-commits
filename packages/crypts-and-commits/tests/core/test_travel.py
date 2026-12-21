import json
from datetime import UTC, datetime
from pathlib import Path

import frontmatter
import pytest
from cac.core import budget, config, frontmatter_utils, quest, references, region, search_index, travel, wanderer, world

START = datetime(2026, 12, 21, 3, 18, 0, tzinfo=UTC)
COMMIT = "ABCDEF1234567"


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> list[datetime]:
    """A settable clock shared by travel names and log timestamps."""
    now = [START]
    monkeypatch.setattr(frontmatter_utils, "utcnow", lambda: now[0])
    return now


@pytest.fixture
def scout(tmp_path: Path, clock: list[datetime]) -> Path:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")
    wanderer.create_wanderer(tmp_path, "scout", "Body.", "Summary.", ["backend"])
    wanderer.set_enabled(tmp_path, "scout", True)
    return tmp_path


def test_start_writes_archived_travel_with_generated_name(scout: Path) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)

    assert name == "scout-20261221T031800Z"
    path = scout / ".sourcebook" / config.ARCHIVE_DIR_NAME / config.TRAVEL_DIR_NAME / f"{name}.md"
    assert path.exists()
    post = frontmatter.load(path)
    assert post["wanderer"] == "scout"
    assert post["run_commit"] == COMMIT.lower()
    assert post["archived"] is True
    assert post["created_on"] == "2026-12-21T03:18:00Z"
    assert post.content.startswith(f"# Travel: {name}\n\n## Log\n\n### Started - 2026-12-21T03:18:00Z - John Hoff")
    assert f"Wanderer scout set out from commit {COMMIT.lower()}." in post.content


def test_start_uses_custom_message(scout: Path) -> None:
    name = travel.start_travel(scout, "scout", COMMIT, "Mutating core/budget.py first.")

    assert "Mutating core/budget.py first." in travel.read_metadata(scout, name)[1]


def test_start_in_same_second_collides_without_writing(scout: Path) -> None:
    name = travel.start_travel(scout, "scout", COMMIT, "First.")

    with pytest.raises(travel.TravelAlreadyExistsError):
        travel.start_travel(scout, "scout", COMMIT, "Second.")

    assert "Second." not in travel.read_metadata(scout, name)[1]


def test_start_refuses_disabled_and_missing_wanderers(scout: Path) -> None:
    wanderer.set_enabled(scout, "scout", False)

    with pytest.raises(travel.WandererNotEnabledError):
        travel.start_travel(scout, "scout", COMMIT)
    with pytest.raises(wanderer.WandererNotFoundError):
        travel.start_travel(scout, "nobody", COMMIT)
    assert travel.list_travels(scout) == []


@pytest.mark.parametrize("commit", ["abc", "xyz1234", "", None])
def test_start_refuses_malformed_run_commit(scout: Path, commit: str | None) -> None:
    with pytest.raises(travel.InvalidRunCommitError):
        travel.start_travel(scout, "scout", commit)

    assert travel.list_travels(scout) == []


def test_quest_run_commit_errors_are_unchanged(tmp_path: Path) -> None:
    """Quests share the run-commit check but still raise their own error type."""
    world.initialize_world(tmp_path)
    with pytest.raises(quest.QuestError, match="quest run commit must be"):
        quest.create_quest(tmp_path, "q001-x", "Body.", "Summary.", "Origin.", run_commit="nothex")


def test_log_progress_appends_ordered_entries(scout: Path, clock: list[datetime]) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)
    clock[0] = datetime(2026, 12, 21, 3, 20, 0, tzinfo=UTC)
    travel.log_progress(scout, name, "Found a surviving mutant.")
    clock[0] = datetime(2026, 12, 21, 3, 25, 0, tzinfo=UTC)
    travel.log_progress(scout, name, "Offered q001.")

    metadata, body = travel.read_metadata(scout, name)
    headings = [line for line in body.splitlines() if line.startswith("### ")]
    assert headings == [
        "### Started - 2026-12-21T03:18:00Z - John Hoff",
        "### Progress - 2026-12-21T03:20:00Z - John Hoff",
        "### Progress - 2026-12-21T03:25:00Z - John Hoff",
    ]
    assert body.index("Found a surviving mutant.") < body.index("Offered q001.")
    assert metadata["updated_on"] == "2026-12-21T03:25:00Z"
    assert metadata["created_on"] == "2026-12-21T03:18:00Z"


@pytest.mark.parametrize("message", ["", "   ", None])
def test_log_progress_requires_a_message(scout: Path, message: str | None) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)
    before = travel.read_metadata(scout, name)

    with pytest.raises(travel.EmptyTravelMessageError):
        travel.log_progress(scout, name, message)

    assert travel.read_metadata(scout, name) == before


def test_log_progress_missing_travel_raises(tmp_path: Path) -> None:
    with pytest.raises(travel.TravelNotFoundError):
        travel.log_progress(tmp_path, "nowhere-20260101T000000Z", "Text.")


def test_logging_survives_wanderer_disable_and_delete(scout: Path) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)

    wanderer.set_enabled(scout, "scout", False)
    travel.log_progress(scout, name, "Still going after disable.")
    wanderer.delete_wanderer(scout, "scout")
    travel.log_progress(scout, name, "Still going after delete.")

    body = travel.read_metadata(scout, name)[1]
    assert "after disable" in body and "after delete" in body
    assert travel.list_travels(scout, "scout") == [name]


def test_list_filters_by_wanderer_and_sorts(scout: Path, clock: list[datetime]) -> None:
    wanderer.create_wanderer(scout, "alpha", "Body.", "Summary.", ["backend"])
    wanderer.set_enabled(scout, "alpha", True)
    late = travel.start_travel(scout, "scout", COMMIT)
    clock[0] = datetime(2026, 12, 20, 0, 0, 0, tzinfo=UTC)
    early = travel.start_travel(scout, "scout", COMMIT)
    other = travel.start_travel(scout, "alpha", COMMIT)

    assert travel.list_travels(scout) == sorted([late, early, other])
    assert travel.list_travels(scout, "scout") == [early, late]
    assert travel.list_travels(scout, "ghost") == []


def test_get_payload_continues_long_logs_within_budget(scout: Path, clock: list[datetime]) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)
    for index in range(60):
        travel.log_progress(scout, name, f"Entry {index}: " + "x" * 600)

    payload = travel.get_payload(scout, name)
    pages, cursor = [], None
    while True:
        page = budget.fit_response(payload, cursor, "travel_get")
        assert len(json.dumps(page, separators=(",", ":"))) <= config.RESPONSE_BUDGET
        pages.append(page["body"])
        cursor = page.get("next_cursor")
        if cursor is None:
            break

    assert len(pages) > 1
    assert "".join(pages) == payload["body"]


def test_travels_search_only_with_archived_and_stay_fresh(scout: Path) -> None:
    name = travel.start_travel(scout, "scout", COMMIT)
    search_index.rebuild_index(scout)

    assert search_index.search(scout, "scout", object_type="travel") == []
    hits = search_index.search(scout, "scout", object_type="travel", include_archived=True)
    assert [(hit.name, hit.archived) for hit in hits] == [(name, True)]

    travel.log_progress(scout, name, "Located a gremlin.")
    assert search_index.search(scout, "gremlin", object_type="travel", include_archived=True)
    assert search_index.index_counts(scout)["travel"] == 1


def test_travels_do_not_disturb_reference_inventories(scout: Path) -> None:
    travel.start_travel(scout, "scout", COMMIT)

    inventory = references.Inventory(scout)
    for domain in ("boss", "campaign", "rumor", "quest"):
        assert inventory.names(domain) == []
