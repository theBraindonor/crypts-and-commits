from pathlib import Path

import pytest
from cac.core import region
from cac.core.references import encoded
from cac.mcp import region as mcp_region


def test_region_get_returns_metadata_summary_and_body(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.", "src/backend")

    result = mcp_region.region_get("backend")

    assert result["summary"] == "Summary."
    assert result["body"].strip() == "Body."
    assert result["metadata"]["path"] == "src/backend"
    assert "summary" not in result["metadata"]


def test_region_get_missing_raises() -> None:
    with pytest.raises(region.RegionNotFoundError):
        mcp_region.region_get("missing")


def test_region_list_returns_items_and_cursor(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")
    region.create_region(tmp_path, "frontend", "Body.", "Summary.")

    result = mcp_region.region_list()

    assert result["items"] == ["backend", "frontend"]
    assert result["next_cursor"] is None


def test_region_create_returns_new_region() -> None:
    result = mcp_region.region_create("backend", "Body.", "Summary.", "src/backend")

    assert result == {"name": "backend", "path": "src/backend", "body": "Body."}


def test_region_update_replaces_body(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Old.", "Summary.")

    result = mcp_region.region_update("backend", "New.", "New summary.")

    assert result["body"].strip() == "New."


def test_region_create_and_update_keep_the_lines_of_a_crlf_body() -> None:
    for operation, text in ((mcp_region.region_create, "- one\n- two"), (mcp_region.region_update, "- three\n\nEnd.")):
        result = operation("backend", text.replace("\n", "\r\n"), "Summary.")

        assert result["body"] == text
        assert mcp_region.region_get("backend")["body"] == text


def test_region_delete_removes_file(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")

    result = mcp_region.region_delete("backend")

    assert not region.exists(tmp_path, "backend")
    assert result["deleted"].endswith("backend.md")


def test_region_set_summary_updates_summary(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Old summary.")

    mcp_region.region_set_summary("backend", "New summary.")

    assert region.read_summary(tmp_path, "backend") == "New summary."


def test_region_set_path_updates_path(tmp_path: Path) -> None:
    region.create_region(tmp_path, "backend", "Body.", "Summary.")

    result = mcp_region.region_set_path("backend", "packages/backend")

    assert result["path"] == "packages/backend"
    assert region.read_region(tmp_path, "backend").path == "packages/backend"


def test_region_list_pages_fit_the_response_budget_as_compact_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    names = [f"region-{index:02d}" for index in range(12)]
    for name in names:
        region.create_region(tmp_path, name, "Body.", "Summary.")
    monkeypatch.setattr("cac.core.config.RESPONSE_BUDGET", 80)

    seen, cursor, pages = [], None, 0
    while True:
        page = mcp_region.region_list(cursor)
        assert len(encoded(page)) <= 80
        seen.extend(page["items"])
        pages += 1
        cursor = page["next_cursor"]
        if cursor is None:
            break

    assert seen == names
    assert pages > 1
