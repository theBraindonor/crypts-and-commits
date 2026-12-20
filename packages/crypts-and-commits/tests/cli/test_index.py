from collections.abc import Callable
from pathlib import Path

from cac.cli.app import app
from typer.testing import CliRunner

runner = CliRunner()


def test_status_before_rebuild_reports_no_index() -> None:
    result = runner.invoke(app, ["index", "status"])

    assert result.exit_code == 0
    assert "No index has been built yet" in result.output
    assert "cac index rebuild" in result.output


def test_rebuild_reports_indexed_count(seed_world: Callable[[], None], create_campaign: Callable[..., None]) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])

    result = runner.invoke(app, ["index", "rebuild"])

    assert result.exit_code == 0
    assert "3" in result.output


def test_status_after_rebuild_reports_counts_by_type(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "status"])

    assert result.exit_code == 0
    assert "3 item(s) indexed" in result.output
    assert "encounter: 1" in result.output
    assert "world: 1" in result.output
    assert "campaign: 1" in result.output


def test_search_finds_matching_lore(seed_world: Callable[[], None]) -> None:
    seed_world()
    runner.invoke(app, ["lore", "create", "clean-code", "--body", "Keep functions short.", "--summary", "Summary."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "functions", "--type", "lore"])

    assert result.exit_code == 0
    assert "[lore]" in result.output
    assert "clean-code" in result.output
    assert "enabled" in result.output


def test_search_finds_matching_region(seed_world: Callable[[], None]) -> None:
    seed_world()
    runner.invoke(app, ["region", "create", "backend", "--body", "FastAPI service internals.", "--summary", "Summary."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "FastAPI", "--type", "region"])

    assert result.exit_code == 0
    assert "[region]" in result.output
    assert "backend" in result.output


def test_search_finds_matching_campaign(seed_world: Callable[[], None], create_campaign: Callable[..., None]) -> None:
    seed_world()
    create_campaign(body="Recover the distinctive-campaign-hoard.")
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "distinctive-campaign-hoard", "--type", "campaign"])

    assert result.exit_code == 0
    assert "[campaign]" in result.output
    assert "opening-gambit" in result.output


def test_search_finds_matching_world(seed_world: Callable[[], None]) -> None:
    seed_world()
    runner.invoke(app, ["world", "set-body", "--body", "This world is about distinctive-world-phrase content."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "distinctive-world-phrase", "--type", "world"])

    assert result.exit_code == 0
    assert "[world]" in result.output


def test_search_before_rebuild_reports_no_index() -> None:
    result = runner.invoke(app, ["index", "search", "goblins"])

    assert result.exit_code == 0
    assert "No index has been built yet" in result.output


def test_search_finds_matching_encounter(seed_world: Callable[[], None], create_campaign: Callable[..., None]) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "goblins"])

    assert result.exit_code == 0
    assert "RANK  SCORE   TYPE        NAME  STATUS  UPDATED" in result.output
    assert "#1" in result.output
    assert "[encounter]" in result.output
    assert "goblin-ambush" in result.output
    assert "draft" in result.output


def test_search_no_match_reports_no_results(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "dragons"])

    assert result.exit_code == 0
    assert "No results" in result.output


def test_search_max_results_and_skip_narrow_the_page(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    for i in range(3):
        runner.invoke(
            app, ["encounter", "create", f"goblin-ambush-{i}", "-c", "opening-gambit", "--body", "Fight goblins."]
        )
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "goblins", "--max-results", "1", "--skip", "1"])

    assert result.exit_code == 0
    assert "#2" in result.output


def test_search_invalid_type_exits_nonzero(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "goblins", "--type", "bogus"])

    assert result.exit_code != 0
    assert "Unknown document type" in result.output


def test_search_snippet_tokens_narrows_excerpt(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    body = "goblins " + " ".join(f"word{i}" for i in range(40))
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", body])
    runner.invoke(app, ["index", "rebuild"])

    short_result = runner.invoke(app, ["index", "search", "goblins", "--snippet-tokens", "1"])
    long_result = runner.invoke(app, ["index", "search", "goblins", "--snippet-tokens", "64"])

    assert short_result.exit_code == 0
    assert long_result.exit_code == 0
    assert "word39" not in short_result.output
    assert "word39" in long_result.output


def test_search_invalid_snippet_tokens_exits_nonzero(
    seed_world: Callable[[], None], create_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign()
    runner.invoke(app, ["encounter", "create", "goblin-ambush", "-c", "opening-gambit", "--body", "Fight goblins."])
    runner.invoke(app, ["index", "rebuild"])

    result = runner.invoke(app, ["index", "search", "goblins", "--snippet-tokens", "65"])

    assert result.exit_code != 0
    assert "snippet_tokens" in result.output


def test_search_excludes_archived_campaign_by_default_and_includes_with_flag(
    seed_world: Callable[[], None], create_campaign: Callable[..., None], open_campaign: Callable[..., None]
) -> None:
    seed_world()
    create_campaign(body="Recover the goblin hoard.")
    open_campaign()
    runner.invoke(app, ["campaign", "complete", "opening-gambit", "--message", "Shipped."])
    runner.invoke(app, ["campaign", "archive", "opening-gambit"])
    runner.invoke(app, ["index", "rebuild"])

    default_result = runner.invoke(app, ["index", "search", "goblin", "--type", "campaign"])
    included_result = runner.invoke(app, ["index", "search", "goblin", "--type", "campaign", "--include-archived"])

    assert default_result.exit_code == 0
    assert "No results" in default_result.output
    assert included_result.exit_code == 0
    assert "opening-gambit" in included_result.output
    assert "(archived)" in included_result.output


def test_stale_search_exits_without_hits_and_status_explains_recovery(tmp_path):
    from cac.cli.app import app
    from cac.core import campaign, search_index
    from typer.testing import CliRunner

    campaign.create_campaign(tmp_path, "c001-work", "Secretmatch")
    search_index.rebuild_index(tmp_path)
    path = campaign.campaign_path(tmp_path, "c001-work")
    path.write_bytes(path.read_bytes() + b"\nChanged")
    result = CliRunner().invoke(app, ["index", "search", "Secretmatch"])
    assert result.exit_code == 1
    assert "Stale index" in result.output and "Secretmatch" not in result.output
    assert "developer" not in result.output.lower() and "cac index rebuild" in result.output
    result = CliRunner().invoke(app, ["index", "status"])
    assert result.exit_code == 0
    assert "indexed snapshot" in result.output and "stale" in result.output
    assert search_index.INDEX_REBUILD_RECOVERY in result.output


def test_search_finds_matching_ruling(seed_world: Callable[[], None]) -> None:
    from cac.core import campaign, ruling

    seed_world()
    root = Path.cwd()
    campaign.create_campaign(root, "c001-work", "Tactics")
    campaign.open_campaign(root, "c001-work")
    runner.invoke(app, ["index", "rebuild"])
    ruling.create_ruling(root, "c001-e000-scope", "distinctive-ruling-decree", "Summary", "GM")
    result = runner.invoke(app, ["index", "search", "distinctive-ruling-decree", "--type", "ruling"])
    assert result.exit_code == 0, result.output
    assert "[ruling] c001-e000-scope" in result.output


def test_search_help_names_every_searchable_type() -> None:
    import re

    from cac.core import config

    result = runner.invoke(app, ["index", "search", "--help"], env={"COLUMNS": "200"})
    assert result.exit_code == 0, result.output
    missing = [t for t in config.SEARCH_INDEX_OBJECT_TYPES if not re.search(rf"\b{re.escape(t)}\b", result.output)]
    assert missing == [], f"cac index search --help omits searchable types: {missing}"
