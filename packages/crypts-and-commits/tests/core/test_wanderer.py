import json
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

import pytest
from cac.core import budget, config, git_utils, referrers, region, search_index, wanderer

LATER = datetime(2030, 1, 2, 3, 4, 5, tzinfo=UTC)
SECTIONS = ("Purpose", "Process", "Changes Allowed", "Tools and Techniques Allowed", "Outcome")


@pytest.fixture
def regions(tmp_path: Path) -> Path:
    for name in ("backend", "frontend"):
        region.create_region(tmp_path, name, "Body.", "Summary.")
    return tmp_path


def test_list_wanderers_returns_empty_when_no_directory(tmp_path: Path) -> None:
    assert wanderer.list_wanderers(tmp_path) == []


def test_template_body_has_the_five_sections() -> None:
    body = wanderer.template_body()

    headings = [line[3:] for line in body.splitlines() if line.startswith("## ")]
    assert tuple(headings) == SECTIONS


def test_create_wanderer_writes_disabled_record_with_regions(regions: Path) -> None:
    path = wanderer.create_wanderer(regions, "mutation-testing", "# Body", "Finds test gaps.", ["frontend", "backend"])

    assert path == regions / ".sourcebook" / config.WANDERER_DIR_NAME / "mutation-testing.md"
    metadata, body = wanderer.read_metadata(regions, "mutation-testing")
    assert metadata["name"] == "mutation-testing"
    assert metadata["enabled"] is False
    assert metadata["regions"] == ["backend", "frontend"]
    assert metadata["summary"] == "Finds test gaps."
    assert metadata["created_by"] == "John Hoff"
    assert metadata["created_on"] == "2026-07-23T18:04:12Z"
    assert body == "# Body"


def test_create_wanderer_deduplicates_regions(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend", "backend"])

    assert wanderer.read_wanderer(regions, "w").regions == ["backend"]


@pytest.mark.parametrize("given", [[], None])
def test_create_wanderer_requires_a_region(regions: Path, given: list[str] | None) -> None:
    with pytest.raises(wanderer.WandererRegionRequiredError):
        wanderer.create_wanderer(regions, "w", "Body.", "Summary.", given)

    assert not wanderer.exists(regions, "w")


def test_create_wanderer_refuses_missing_region(regions: Path) -> None:
    with pytest.raises(region.RegionNotFoundError, match="nowhere"):
        wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend", "nowhere"])

    assert not wanderer.exists(regions, "w")


def test_create_wanderer_refuses_duplicate(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    with pytest.raises(wanderer.WandererAlreadyExistsError):
        wanderer.create_wanderer(regions, "w", "Other.", "Summary.", ["backend"])


@pytest.mark.parametrize("name", ["bad name!", ".", ".."])
def test_create_wanderer_rejects_invalid_names(regions: Path, name: str) -> None:
    with pytest.raises(wanderer.InvalidWandererNameError):
        wanderer.create_wanderer(regions, name, "Body.", "Summary.", ["backend"])


def test_create_wanderer_rejects_long_summary(regions: Path) -> None:
    with pytest.raises(wanderer.SummaryTooLongError):
        wanderer.create_wanderer(regions, "w", "Body.", "x" * (config.SUMMARY_MAX_LENGTH + 1), ["backend"])

    assert not wanderer.exists(regions, "w")


def test_create_wanderer_propagates_git_identity_error(regions: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _raise(root: Path) -> str:
        raise git_utils.GitIdentityError("no identity")

    monkeypatch.setattr(git_utils, "current_git_user", _raise)

    with pytest.raises(git_utils.GitIdentityError):
        wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    assert not wanderer.exists(regions, "w")


def test_update_wanderer_replaces_body_and_summary(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Old.", "Old summary.", ["backend"])

    wanderer.update_wanderer(regions, "w", "New.", "New summary.")

    metadata, body = wanderer.read_metadata(regions, "w")
    assert body == "New."
    assert metadata["summary"] == "New summary."
    assert metadata["regions"] == ["backend"]


def test_update_missing_wanderer_raises(tmp_path: Path) -> None:
    with pytest.raises(wanderer.WandererNotFoundError):
        wanderer.update_wanderer(tmp_path, "missing", "Body.", "Summary.")


def test_enable_and_disable(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    assert wanderer.set_enabled(regions, "w", True).enabled is True
    assert wanderer.read_metadata(regions, "w")[0]["enabled"] is True
    assert wanderer.set_enabled(regions, "w", False).enabled is False


def test_assign_region_adds_and_is_idempotent(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    assert wanderer.assign_region(regions, "w", "frontend").regions == ["backend", "frontend"]
    assert wanderer.assign_region(regions, "w", "frontend").regions == ["backend", "frontend"]
    # Recorded only on the wanderer, never back on the region.
    assert "wanderers" not in region.read_metadata(regions, "frontend")[0]


def test_assign_missing_region_raises(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    with pytest.raises(region.RegionNotFoundError):
        wanderer.assign_region(regions, "w", "nowhere")


def test_unassign_region_removes_and_absent_is_noop(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend", "frontend"])

    assert wanderer.unassign_region(regions, "w", "frontend").regions == ["backend"]
    assert wanderer.unassign_region(regions, "w", "frontend").regions == ["backend"]


def test_unassign_last_region_is_refused(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    with pytest.raises(wanderer.WandererRegionRequiredError, match="only region"):
        wanderer.unassign_region(regions, "w", "backend")

    assert wanderer.read_wanderer(regions, "w").regions == ["backend"]


def test_delete_wanderer_removes_file(regions: Path) -> None:
    path = wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    assert wanderer.delete_wanderer(regions, "w") == path
    assert not path.exists()


def test_delete_missing_wanderer_raises(tmp_path: Path) -> None:
    with pytest.raises(wanderer.WandererNotFoundError):
        wanderer.delete_wanderer(tmp_path, "missing")


def test_get_payload_splits_summary_from_metadata(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body [tool.uv].", "Summary [x].", ["backend"])

    payload = wanderer.get_payload(regions, "w")

    assert payload["summary"] == "Summary [x]."
    assert payload["body"] == "Body [tool.uv]."
    assert "summary" not in payload["metadata"]
    assert payload["metadata"]["regions"] == ["backend"]


def test_page_wanderers_fits_the_budget(regions: Path) -> None:
    names = [f"wanderer-{index:03d}-{'x' * 200}" for index in range(150)]
    for name in names:
        wanderer.create_wanderer(regions, name, "Body.", "Summary.", ["backend"])

    collected, cursor = [], None
    while True:
        page = wanderer.page_wanderers(regions, cursor)
        emitted = json.dumps({"items": page.items, "next_cursor": page.next_cursor}, separators=(",", ":"))
        assert len(emitted) <= config.RESPONSE_BUDGET
        collected.extend(page.items)
        cursor = page.next_cursor
        if cursor is None:
            break

    assert collected == sorted(names)


def test_page_wanderers_rejects_bad_cursor(regions: Path) -> None:
    with pytest.raises(budget.InvalidCursorError):
        wanderer.page_wanderers(regions, "not-a-cursor")


def test_region_delete_is_refused_while_a_wanderer_names_it(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    assert referrers.region_referrers(regions, "backend") == ["wanderer w (regions)"]
    with pytest.raises(referrers.ReferencedRecordError, match=r"wanderer w \(regions\)"):
        region.delete_region(regions, "backend")

    wanderer.assign_region(regions, "w", "frontend")
    wanderer.unassign_region(regions, "w", "backend")
    region.delete_region(regions, "backend")
    assert not region.exists(regions, "backend")


def test_wanderers_are_searchable_and_report_enabled_status(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Hunts surviving mutants.", "Mutation testing.", ["backend"])
    search_index.rebuild_index(regions)

    hits = search_index.search(regions, "mutants", object_type=config.SEARCH_INDEX_OBJECT_TYPE_WANDERER)
    assert [(hit.object_type, hit.name, hit.status) for hit in hits] == [("wanderer", "w", "disabled")]
    # The summary is indexed too.
    assert search_index.search(regions, "mutation", object_type="wanderer")

    wanderer.set_enabled(regions, "w", True)
    assert search_index.search(regions, "mutants", object_type="wanderer")[0].status == "enabled"

    wanderer.delete_wanderer(regions, "w")
    assert search_index.search(regions, "mutants", object_type="wanderer") == []


def test_rebuild_counts_wanderers_and_index_stays_fresh(regions: Path) -> None:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])

    search_index.rebuild_index(regions)

    assert search_index.index_counts(regions)["wanderer"] == 1
    wanderer.update_wanderer(regions, "w", "Changed body.", "Summary.")
    # Incremental sync keeps the content snapshot current, so search still works.
    assert search_index.search(regions, "Changed", object_type="wanderer")


def _record(root: Path) -> Path:
    return wanderer.wanderer_dir(root) / "w.md"


@pytest.fixture
def scout(regions: Path) -> Path:
    wanderer.create_wanderer(regions, "w", "Body.", "Summary.", ["backend"])
    return regions


def test_a_new_wanderer_has_no_memory(scout: Path) -> None:
    assert wanderer.read_memory(scout, "w") is None
    assert "memory" not in wanderer.get_payload(scout, "w")["metadata"]


@pytest.mark.parametrize("enabled", [False, True])
def test_set_memory_replaces_only_the_memory(scout: Path, identity: Callable[..., None], enabled: bool) -> None:
    wanderer.set_enabled(scout, "w", enabled)
    before, body = wanderer.read_metadata(scout, "w")
    identity(user="Runner", when=LATER)

    assert wanderer.set_memory(scout, "w", "First.") == "First."
    assert wanderer.set_memory(scout, "w", "Second.") == "Second."

    after, after_body = wanderer.read_metadata(scout, "w")
    stamps = {"updated_by": "Runner", "updated_on": "2030-01-02T03:04:05Z"}
    assert after == {**before, **stamps, "memory": "Second."}
    assert after_body == body
    assert wanderer.get_payload(scout, "w")["metadata"]["memory"] == "Second."


@pytest.mark.parametrize("blank", ["", "  \n\t "])
def test_blank_text_clears_the_memory(scout: Path, blank: str) -> None:
    wanderer.set_memory(scout, "w", "Notes.")

    assert wanderer.set_memory(scout, "w", blank) is None

    assert wanderer.read_memory(scout, "w") is None
    assert "memory" not in wanderer.read_metadata(scout, "w")[0]


def test_memory_text_is_read_back_exactly_without_outer_whitespace(scout: Path) -> None:
    text = "Next: try `recovery`.\n\n---\n- dead end: [tool.uv]\n  - indented: yes"

    assert wanderer.set_memory(scout, "w", f"\n  {text}  \n") == text

    assert wanderer.read_memory(scout, "w") == text
    assert wanderer.read_wanderer(scout, "w").body == "Body."


def test_memory_line_endings_are_normalized_before_the_limit_and_the_comparison(scout: Path) -> None:
    text = "a\n" * 499 + "bb"
    assert len(text) == config.WANDERER_MEMORY_MAX_LENGTH

    assert wanderer.set_memory(scout, "w", text.replace("\n", "\r\n")) == text

    stored = _record(scout).read_bytes()
    assert wanderer.set_memory(scout, "w", text) == text
    assert _record(scout).read_bytes() == stored


def test_memory_limit_counts_the_stripped_text(scout: Path) -> None:
    limit = config.WANDERER_MEMORY_MAX_LENGTH
    assert limit == 1000
    assert wanderer.set_memory(scout, "w", "x" * limit) == "x" * limit
    assert wanderer.set_memory(scout, "w", "\n" + "y" * limit + "\n") == "y" * limit
    before = _record(scout).read_bytes()

    with pytest.raises(wanderer.MemoryTooLongError, match="1001 characters.*maximum of 1000"):
        wanderer.set_memory(scout, "w", "z" * (limit + 1))

    assert _record(scout).read_bytes() == before


def test_set_memory_that_changes_nothing_writes_nothing(scout: Path, identity: Callable[..., None]) -> None:
    identity(user="Someone else", when=LATER)
    untouched = _record(scout).read_bytes()
    assert wanderer.set_memory(scout, "w", " ") is None
    assert _record(scout).read_bytes() == untouched

    identity()
    wanderer.set_memory(scout, "w", "Notes.")
    stored = _record(scout).read_bytes()
    identity(user="Someone else", when=LATER)
    assert wanderer.set_memory(scout, "w", "Notes.\n") == "Notes."
    assert _record(scout).read_bytes() == stored


@pytest.mark.parametrize(
    "change",
    [
        pytest.param(lambda root: wanderer.update_wanderer(root, "w", "New.", "New summary."), id="update"),
        pytest.param(lambda root: wanderer.set_enabled(root, "w", True), id="enable"),
        pytest.param(lambda root: wanderer.set_enabled(root, "w", False), id="disable"),
        pytest.param(lambda root: wanderer.assign_region(root, "w", "extra"), id="assign-region"),
        pytest.param(lambda root: wanderer.unassign_region(root, "w", "frontend"), id="unassign-region"),
    ],
)
def test_definition_changes_keep_the_memory(scout: Path, change: Callable[[Path], object]) -> None:
    region.create_region(scout, "extra", "Body.", "Summary.")
    wanderer.assign_region(scout, "w", "frontend")
    wanderer.set_memory(scout, "w", "Notes.")

    change(scout)

    assert wanderer.read_memory(scout, "w") == "Notes."


def test_set_memory_needs_an_existing_wanderer(regions: Path) -> None:
    with pytest.raises(wanderer.WandererNotFoundError):
        wanderer.set_memory(regions, "missing", "Notes.")
    with pytest.raises(wanderer.InvalidWandererNameError):
        wanderer.set_memory(regions, "../w", "Notes.")


def test_memory_is_not_searchable_and_keeps_the_index_fresh(scout: Path) -> None:
    search_index.rebuild_index(scout)

    wanderer.set_memory(scout, "w", "Platypus notes.")

    assert search_index.search(scout, "Platypus") == []
    assert search_index.search(scout, "Body", object_type="wanderer")
    assert search_index.status(scout)["freshness"] == "fresh"
    search_index.rebuild_index(scout)
    assert search_index.search(scout, "Platypus") == []
