import sqlite3
from contextlib import closing
from pathlib import Path

import frontmatter
import pytest
from cac.core import campaign, config, frontmatter_utils, index_snapshot, search_index, world
from cac.core.paths import search_index_db_path
from cac.core.recovery import Recovery, RecoveryError


def index_bodies(root):
    with closing(sqlite3.connect(search_index_db_path(root))) as connection:
        return dict(
            connection.execute(
                f"SELECT name,body FROM {config.SEARCH_INDEX_FTS_TABLE} WHERE object_type='campaign'"
            ).fetchall()
        )


def change_body(root, path, body):
    post = frontmatter.load(path)
    post.content = body
    frontmatter_utils.write_post(root, path, post)


def test_recovery_is_scoped_to_affected_files_and_rows(tmp_path):
    world.initialize_world(tmp_path)
    affected = campaign.create_campaign(tmp_path, "affected", "Before")
    unrelated = campaign.create_campaign(tmp_path, "unrelated", "Before")
    search_index.rebuild_index(tmp_path)
    before = affected.read_bytes()
    with pytest.raises(OSError), Recovery(tmp_path, [affected]):
        post = frontmatter.load(affected)
        post.content = "Failed change"
        frontmatter_utils.write_post(tmp_path, affected, post)
        other = frontmatter.load(unrelated)
        other.content = "Independent change"
        frontmatter_utils.write_post(tmp_path, unrelated, other)
        raise OSError("Operation failed")
    assert affected.read_bytes() == before
    assert frontmatter.load(unrelated).content == "Independent change"
    assert index_bodies(tmp_path) == {"affected": "Before", "unrelated": "Independent change"}


def test_failed_index_recovery_still_restores_files_and_identifies_rows(tmp_path, monkeypatch):
    world.initialize_world(tmp_path)
    path = campaign.create_campaign(tmp_path, "affected", "Before")
    search_index.rebuild_index(tmp_path)
    before = path.read_bytes()

    def fail_restore(self):
        raise sqlite3.OperationalError("Index locked during recovery")

    monkeypatch.setattr(Recovery, "_restore_index", fail_restore)
    with pytest.raises(RecoveryError, match="recovery incomplete") as error, Recovery(tmp_path, [path]):
        post = frontmatter.load(path)
        post.content = "Partial change"
        frontmatter_utils.write_post(tmp_path, path, post)
        raise OSError("Original failure")
    assert path.read_bytes() == before
    assert index_bodies(tmp_path)["affected"] == "Partial change"
    assert "affected" in str(error.value) and "index rows" in str(error.value)


@pytest.mark.parametrize("locked_count", [1, 2])
def test_recovery_continues_after_a_file_cannot_be_restored(tmp_path, monkeypatch, locked_count):
    world.initialize_world(tmp_path)
    paths = [campaign.create_campaign(tmp_path, name, "Before") for name in ("c001-first", "c002-second")]
    search_index.rebuild_index(tmp_path)
    before = {path: path.read_bytes() for path in paths}
    locked = paths[:locked_count]
    write_bytes = Path.write_bytes

    def denied(self, data):
        if self in locked:
            raise PermissionError("File locked during recovery")
        return write_bytes(self, data)

    with pytest.raises(RecoveryError, match="recovery incomplete") as error, Recovery(tmp_path, paths):
        for path in paths:
            change_body(tmp_path, path, "Partial change")
        monkeypatch.setattr(Path, "write_bytes", denied)
        raise OSError("Original failure")

    for path in paths:
        if path in locked:
            assert str(path) in str(error.value)
            assert frontmatter.load(path).content == "Partial change"
        else:
            assert path.read_bytes() == before[path]


def test_recovery_runs_on_keyboard_interrupt(tmp_path):
    world.initialize_world(tmp_path)
    path = campaign.create_campaign(tmp_path, "affected", "Before")
    search_index.rebuild_index(tmp_path)
    before = path.read_bytes()

    with pytest.raises(KeyboardInterrupt), Recovery(tmp_path, [path]):
        change_body(tmp_path, path, "Partial change")
        raise KeyboardInterrupt

    assert path.read_bytes() == before
    assert index_bodies(tmp_path) == {"affected": "Before"}


@pytest.mark.parametrize("record", ["existing", "created"])
def test_disappeared_index_is_reported_with_the_original_error(tmp_path, record):
    world.initialize_world(tmp_path)
    path = campaign.campaign_dir(tmp_path) / "affected.md"
    if record == "existing":
        campaign.create_campaign(tmp_path, "affected", "Before")
    search_index.rebuild_index(tmp_path)
    before = path.read_bytes() if record == "existing" else None

    with pytest.raises(RecoveryError, match="recovery incomplete") as error, Recovery(tmp_path, [path]):
        if record == "existing":
            change_body(tmp_path, path, "Partial change")
        else:
            campaign.create_campaign(tmp_path, "affected", "New")
        search_index_db_path(tmp_path).unlink()
        raise OSError("Original failure")

    assert "Original failure" in str(error.value) and "index disappeared" in str(error.value)
    assert (path.read_bytes() if path.exists() else None) == before


def test_lost_snapshot_format_is_reported_with_the_index_key(tmp_path):
    world.initialize_world(tmp_path)
    path = campaign.create_campaign(tmp_path, "affected", "Before")
    search_index.rebuild_index(tmp_path)
    before = path.read_bytes()

    with pytest.raises(RecoveryError, match="recovery incomplete") as error, Recovery(tmp_path, [path]):
        change_body(tmp_path, path, "Partial change")
        with closing(sqlite3.connect(search_index_db_path(tmp_path))) as connection, connection:
            connection.execute(f"DROP TABLE {index_snapshot.META}")
        raise OSError("Original failure")

    assert "Original failure" in str(error.value)
    assert "index rows [('campaign', '', 'affected')]" in str(error.value)
    assert path.read_bytes() == before
