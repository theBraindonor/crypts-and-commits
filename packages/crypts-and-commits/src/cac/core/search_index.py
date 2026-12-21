import sqlite3
from contextlib import closing
from dataclasses import asdict, dataclass
from pathlib import Path

import frontmatter
import yaml

from cac.core import config, index_snapshot
from cac.core.config import (
    ARCHIVE_DIR_NAME,
    BOSS_DIR_NAME,
    CAMPAIGN_DIR_NAME,
    ENCOUNTER_DIR_NAME,
    LORE_DIR_NAME,
    QUEST_DIR_NAME,
    REGION_DIR_NAME,
    RULING_DIR_NAME,
    RUMOR_DIR_NAME,
    SEARCH_DEFAULT_MAX_RESULTS,
    SEARCH_DEFAULT_SNIPPET_TOKENS,
    SEARCH_INDEX_BUSY_TIMEOUT_MS,
    SEARCH_INDEX_FTS_TABLE,
    SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN,
    SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER,
    SEARCH_INDEX_OBJECT_TYPE_LORE,
    SEARCH_INDEX_OBJECT_TYPE_QUEST,
    SEARCH_INDEX_OBJECT_TYPE_REGION,
    SEARCH_INDEX_OBJECT_TYPE_RULING,
    SEARCH_INDEX_OBJECT_TYPE_RUMOR,
    SEARCH_INDEX_OBJECT_TYPE_TRAVEL,
    SEARCH_INDEX_OBJECT_TYPE_WANDERER,
    SEARCH_INDEX_OBJECT_TYPE_WORLD,
    SEARCH_INDEX_OBJECT_TYPES,
    SEARCH_MAX_SNIPPET_TOKENS,
    SEARCH_MIN_SNIPPET_TOKENS,
    TRAVEL_DIR_NAME,
    WANDERER_DIR_NAME,
    WORLD_FILE_NAME,
)
from cac.core.paths import search_index_db_path, sourcebook_dir

_CREATE_TABLE_SQL = (
    f"CREATE VIRTUAL TABLE IF NOT EXISTS {SEARCH_INDEX_FTS_TABLE} USING fts5("
    "object_type UNINDEXED, campaign UNINDEXED, name UNINDEXED, status UNINDEXED, updated_on UNINDEXED, "
    "archived UNINDEXED, body, tokenize='porter unicode61')"
)
_BODY_COLUMN_INDEX = 6


class EmptySearchPhraseError(ValueError):
    pass


class InvalidSearchQueryError(ValueError):
    pass


INDEX_REBUILD_RECOVERY = "Run cac index rebuild (CLI only; not exposed over MCP)."
"""Recovery for a missing or stale index. Any session may run the rebuild; it never changes managed records."""


class StaleIndexError(ValueError):
    """No current search evidence; only `cac index rebuild` recovers it."""

    def __init__(self, reason: str):
        self.diagnostic = {
            "code": "stale_index",
            "message": reason[:300],
            "recovery": INDEX_REBUILD_RECOVERY,
        }
        super().__init__(f"Stale index: {reason[:300]} Run cac index rebuild.")


def missing_index_diagnostic() -> dict:
    """The diagnostic carried by results for an index that has never been built."""
    return {"code": "missing_index", "message": "No search index has been built.", "recovery": INDEX_REBUILD_RECOVERY}


def missing_search_result() -> dict:
    """The never-built `index_search` result shape, shared so the MCP wrapper stays thin."""
    return bounded_response({"built": False, "stale": False, "hits": [], "diagnostic": missing_index_diagnostic()})


def bounded_response(result: dict) -> dict:
    from cac.core.references import encoded

    if len(encoded(result)) > config.RESPONSE_BUDGET:
        raise InvalidSearchQueryError("Index response exceeds the budget; lower max_results/snippet_tokens.")
    return result


def _read_connection(root: Path) -> sqlite3.Connection:
    return sqlite3.connect(search_index_db_path(root).resolve().as_uri() + "?mode=ro", uri=True)


def _check_fresh(connection: sqlite3.Connection, root: Path) -> None:
    try:
        index_snapshot.check(connection, root)
    except (ValueError, OSError, sqlite3.Error, yaml.YAMLError, TypeError) as exc:
        raise StaleIndexError(str(exc)) from exc


def status(root: Path) -> dict:
    if not search_index_db_path(root).exists():
        return bounded_response(
            {"built": False, "counts": {}, "freshness": "missing", "diagnostic": missing_index_diagnostic()}
        )
    counts = {}
    try:
        with closing(_read_connection(root)) as connection:
            counts = dict(
                connection.execute(
                    f"SELECT object_type,COUNT(*) FROM {SEARCH_INDEX_FTS_TABLE} GROUP BY object_type"
                ).fetchall()
            )
            _check_fresh(connection, root)
    except (StaleIndexError, sqlite3.Error, OSError) as exc:
        error = exc if isinstance(exc, StaleIndexError) else StaleIndexError(str(exc))
        return bounded_response({"built": True, "counts": counts, "freshness": "stale", "diagnostic": error.diagnostic})
    return bounded_response({"built": True, "counts": counts, "freshness": "fresh", "diagnostic": None})


@dataclass(frozen=True)
class SearchHit:
    rank: int
    score: float
    object_type: str
    campaign: str
    name: str
    status: str
    updated_on: str
    archived: bool
    excerpt: str


def _connect(root: Path) -> sqlite3.Connection:
    """Open and initialize a fresh connection, then transfer ownership to the caller.

    Callers must commit writes and close the connection before returning.
    """
    path = search_index_db_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute(f"PRAGMA busy_timeout = {SEARCH_INDEX_BUSY_TIMEOUT_MS}")
        conn.execute(_CREATE_TABLE_SQL)
        conn.commit()
    except BaseException:
        conn.close()
        raise
    return conn


def rebuild_index(root: Path) -> int:
    """Fully rebuild the index from `.sourcebook` content on disk - a drop-and-reindex, not a
    merge. Returns the total number of items indexed."""
    conn = _connect(root)
    try:
        conn.execute("BEGIN")
        snapshot = index_snapshot.inventory(root)
        conn.execute(f"DROP TABLE IF EXISTS {SEARCH_INDEX_FTS_TABLE}")
        conn.execute(_CREATE_TABLE_SQL)
        count = (
            _reindex_encounters(root, conn)
            + _reindex_world(root, conn)
            + _reindex_lore(root, conn)
            + _reindex_regions(root, conn)
            + _reindex_campaigns(root, conn)
            + _reindex_bosses(root, conn)
            + _reindex_rumors(root, conn)
            + _reindex_quests(root, conn)
            + _reindex_rulings(root, conn)
            + _reindex_wanderers(root, conn)
            + _reindex_travels(root, conn)
        )
        index_snapshot.initialize(conn, snapshot)
        index_snapshot.check(conn, root)
        conn.commit()
        return count
    finally:
        conn.close()


def _reindex_bosses(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import boss

    if not boss.boss_dir(root).exists() and not boss.boss_dir(root, archived=True).exists():
        return 0
    names = boss.list_bosses(root, include_archived=True)
    for name in names:
        metadata, body = boss.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type,campaign,name,status,updated_on,archived,body) VALUES (?,?,?,?,?,?,?)",
            (
                "boss",
                "",
                name,
                metadata["status"],
                metadata.get("updated_on", ""),
                metadata.get("archived", False),
                metadata.get("summary", "") + "\n\n" + body,
            ),
        )
    return len(names)


def _reindex_rumors(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import rumor

    if not rumor.rumor_dir(root).exists() and not rumor.rumor_dir(root, archived=True).exists():
        return 0
    names = rumor.list_rumors(root, include_archived=True)
    for name in names:
        metadata, body = rumor.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type,campaign,name,status,updated_on,archived,body) VALUES (?,?,?,?,?,?,?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_RUMOR,
                "",
                name,
                metadata["status"],
                metadata.get("updated_on", ""),
                metadata.get("archived", False),
                _rumor_text(metadata, body),
            ),
        )
    return len(names)


def _rumor_text(metadata: dict, body: str) -> str:
    """Rumors are searchable by summary, free-text origin, and body."""
    return f"{metadata.get('summary', '')}\n\n{metadata.get('origin', '')}\n\n{body}"


def _reindex_quests(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import quest

    if not quest.quest_dir(root).exists() and not quest.quest_dir(root, archived=True).exists():
        return 0
    names = quest.list_quests(root, include_archived=True)
    for name in names:
        metadata, body = quest.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type,campaign,name,status,updated_on,archived,body) VALUES (?,?,?,?,?,?,?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_QUEST,
                "",
                name,
                metadata["status"],
                metadata.get("updated_on", ""),
                metadata.get("archived", False),
                _quest_text(metadata, body),
            ),
        )
    return len(names)


def _quest_text(metadata: dict, body: str) -> str:
    """Quests are searchable by summary, free-text origin, run details (wanderer, run commit, run
    log reference), and body. Absent run details contribute nothing."""
    fields = [metadata.get(key) for key in ("summary", "origin", "wanderer", "run_commit", "run_log")]
    return "\n\n".join([*(str(value) for value in fields if value), body])


def _reindex_rulings(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import ruling

    if not ruling.ruling_dir(root).exists() and not ruling.ruling_dir(root, archived=True).exists():
        return 0
    names = ruling.list_rulings(root, include_archived=True)
    for name in names:
        metadata, body = ruling.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type,campaign,name,status,updated_on,archived,body) VALUES (?,?,?,?,?,?,?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_RULING,
                "",
                name,
                metadata["status"],
                metadata.get("updated_on", ""),
                metadata.get("archived", False),
                _ruling_text(metadata, body),
            ),
        )
    return len(names)


def _ruling_text(metadata: dict, body: str) -> str:
    """Rulings are searchable by summary, free-text origin, disposition narrative, and body."""
    parts = (metadata.get("summary", ""), metadata.get("origin", ""), metadata.get("resolution") or "", body)
    return "\n\n".join(parts)


def _reindex_encounters(root: Path, conn: sqlite3.Connection) -> int:
    """Index every encounter, live and archived alike - a rebuild must not drop archived content
    from the index, since archiving is a physical move, not a deletion."""
    from cac.core import encounter as encounter_core

    count = 0
    for location, archived in (
        (sourcebook_dir(root) / ENCOUNTER_DIR_NAME, False),
        (sourcebook_dir(root) / ARCHIVE_DIR_NAME / ENCOUNTER_DIR_NAME, True),
    ):
        for parent in sorted(location.iterdir()) if location.exists() else []:
            if parent.is_dir():
                names = encounter_core.list_archived_encounters if archived else encounter_core.list_encounters
                for name in names(root, parent.name):
                    count += _insert_encounter_row(root, conn, parent.name, name, archived=archived)
    return count


def _insert_encounter_row(root: Path, conn: sqlite3.Connection, campaign: str, name: str, *, archived: bool) -> int:
    from cac.core import encounter as encounter_core

    metadata, body = encounter_core.read_metadata(root, campaign, name)
    conn.execute(
        f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
        "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER,
            campaign,
            name,
            metadata.get("status", ""),
            metadata.get("updated_on", ""),
            archived,
            body,
        ),
    )
    return 1


def _reindex_world(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import world as world_core

    try:
        world = world_core.read_world(root)
    except world_core.WorldNotFoundError:
        return 0
    conn.execute(
        f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
        "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            SEARCH_INDEX_OBJECT_TYPE_WORLD,
            "",
            world.metadata.get("name") or SEARCH_INDEX_OBJECT_TYPE_WORLD,
            "",
            world.metadata.get("updated_on", ""),
            False,
            world.body,
        ),
    )
    return 1


def _reindex_lore(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import lore as lore_core

    count = 0
    for name in lore_core.list_lore(root):
        metadata, body = lore_core.read_metadata(root, name)
        status = "enabled" if metadata.get("enabled", True) else "disabled"
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_LORE,
                "",
                name,
                status,
                metadata.get("updated_on", ""),
                False,
                body,
            ),
        )
        count += 1
    return count


def _reindex_regions(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import region as region_core

    count = 0
    for name in region_core.list_regions(root):
        metadata, body = region_core.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_REGION,
                "",
                name,
                "",
                metadata.get("updated_on", ""),
                False,
                body,
            ),
        )
        count += 1
    return count


def _reindex_wanderers(root: Path, conn: sqlite3.Connection) -> int:
    from cac.core import wanderer as wanderer_core

    count = 0
    for name in wanderer_core.list_wanderers(root):
        metadata, body = wanderer_core.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_WANDERER,
                "",
                name,
                _enabled_status(metadata),
                metadata.get("updated_on", ""),
                False,
                _wanderer_text(metadata, body),
            ),
        )
        count += 1
    return count


def _enabled_status(metadata: dict) -> str:
    """Wanderers report enabled/disabled as their search status; a missing flag reads as disabled."""
    return "enabled" if metadata.get("enabled", False) else "disabled"


def _wanderer_text(metadata: dict, body: str) -> str:
    """Wanderers are searchable by summary and body."""
    return f"{metadata.get('summary', '')}\n\n{body}"


def _reindex_travels(root: Path, conn: sqlite3.Connection) -> int:
    """Travels are stored only in the archive, so every row is archived."""
    from cac.core import travel as travel_core

    count = 0
    for name in travel_core.list_travels(root):
        metadata, body = travel_core.read_metadata(root, name)
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                SEARCH_INDEX_OBJECT_TYPE_TRAVEL,
                "",
                name,
                "",
                metadata.get("updated_on", ""),
                True,
                _travel_text(metadata, body),
            ),
        )
        count += 1
    return count


def _travel_text(metadata: dict, body: str) -> str:
    """Travels are searchable by wanderer name, run commit and log body."""
    return f"{metadata.get('wanderer', '')}\n\n{metadata.get('run_commit', '')}\n\n{body}"


def _reindex_campaigns(root: Path, conn: sqlite3.Connection) -> int:
    """Index every campaign, live and archived alike - a rebuild must not drop archived content
    from the index, since archiving is a physical move, not a deletion."""
    from cac.core import campaign as campaign_core

    count = 0
    for name in campaign_core.list_campaigns(root):
        count += _insert_campaign_row(root, conn, name, archived=False)
    for name in campaign_core.list_archived_campaigns(root):
        count += _insert_campaign_row(root, conn, name, archived=True)
    return count


def _insert_campaign_row(root: Path, conn: sqlite3.Connection, name: str, *, archived: bool) -> int:
    from cac.core import campaign as campaign_core

    metadata, body = campaign_core.read_metadata(root, name)
    conn.execute(
        f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
        "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN,
            "",
            name,
            metadata.get("status", ""),
            metadata.get("updated_on", ""),
            archived,
            body,
        ),
    )
    return 1


def _classify(root: Path, path: Path) -> tuple[str, str, str, bool] | None:
    """Map a `.sourcebook` file path to `(object_type, campaign, name, archived)` for incremental
    sync, where `name` is the filename stem (`campaign` is `""` for non-encounter types). A
    campaign/encounter's live and archived locations both classify to the *same* identity - rows
    are keyed by identity, not path - with only `archived` differing, so moving one to the other
    location via `write_post` transparently updates the existing row in place. Returns `None` for
    anything unrecognized."""
    try:
        rel = path.relative_to(sourcebook_dir(root))
    except ValueError:
        return None
    if rel == Path(WORLD_FILE_NAME):
        return SEARCH_INDEX_OBJECT_TYPE_WORLD, "", path.stem, False
    parts = rel.parts
    if len(parts) == 2 and parts[0] == BOSS_DIR_NAME:
        return "boss", "", path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == BOSS_DIR_NAME:
        return "boss", "", path.stem, True
    if len(parts) == 2 and parts[0] == RUMOR_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_RUMOR, "", path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == RUMOR_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_RUMOR, "", path.stem, True
    if len(parts) == 2 and parts[0] == QUEST_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_QUEST, "", path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == QUEST_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_QUEST, "", path.stem, True
    if len(parts) == 2 and parts[0] == RULING_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_RULING, "", path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == RULING_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_RULING, "", path.stem, True
    if len(parts) == 2 and parts[0] == LORE_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_LORE, "", path.stem, False
    if len(parts) == 2 and parts[0] == REGION_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_REGION, "", path.stem, False
    if len(parts) == 2 and parts[0] == WANDERER_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_WANDERER, "", path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == TRAVEL_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_TRAVEL, "", path.stem, True
    if len(parts) == 2 and parts[0] == CAMPAIGN_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN, "", path.stem, False
    if len(parts) == 3 and parts[0] == ENCOUNTER_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER, parts[1], path.stem, False
    if len(parts) == 3 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == CAMPAIGN_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN, "", path.stem, True
    if len(parts) == 4 and parts[0] == ARCHIVE_DIR_NAME and parts[1] == ENCOUNTER_DIR_NAME:
        return SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER, parts[2], path.stem, True
    return None  # anything unrecognized


def sync_write(root: Path, path: Path, post: frontmatter.Post) -> None:
    """Incrementally patch the index for a single create/update, as one short transaction.
    No-op if the index has never been built (see `rebuild_index`) - incremental sync must
    never bring an index into existence on its own - or if `path` isn't an indexed object
    type."""
    if not search_index_db_path(root).exists():
        return
    classified = _classify(root, path)
    if classified is None:
        return
    object_type, campaign, stem, archived = classified

    if object_type == SEARCH_INDEX_OBJECT_TYPE_WORLD:
        name = post.get("name") or SEARCH_INDEX_OBJECT_TYPE_WORLD
        status = ""
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_LORE:
        name = stem
        status = "enabled" if post.get("enabled", True) else "disabled"
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_WANDERER:
        name = stem
        status = _enabled_status(post.metadata)
    else:
        name = stem
        status = post.get("status", "")

    if object_type == "boss":
        text = post.get("summary", "") + "\n\n" + post.content
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_RUMOR:
        text = _rumor_text(post.metadata, post.content)
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_QUEST:
        text = _quest_text(post.metadata, post.content)
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_RULING:
        text = _ruling_text(post.metadata, post.content)
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_WANDERER:
        text = _wanderer_text(post.metadata, post.content)
    elif object_type == SEARCH_INDEX_OBJECT_TYPE_TRAVEL:
        text = _travel_text(post.metadata, post.content)
    else:
        text = post.content

    conn = _connect(root)
    try:
        if object_type == SEARCH_INDEX_OBJECT_TYPE_WORLD:
            conn.execute(f"DELETE FROM {SEARCH_INDEX_FTS_TABLE} WHERE object_type=?", (object_type,))
        conn.execute(
            f"DELETE FROM {SEARCH_INDEX_FTS_TABLE} WHERE object_type = ? AND campaign = ? AND name = ?",
            (object_type, campaign, name),
        )
        conn.execute(
            f"INSERT INTO {SEARCH_INDEX_FTS_TABLE} "
            "(object_type, campaign, name, status, updated_on, archived, body) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                object_type,
                campaign,
                name,
                status,
                post.get("updated_on", ""),
                archived,
                text,
            ),
        )
        index_snapshot.sync(conn, root, path)
        conn.commit()
    finally:
        conn.close()


def sync_delete(root: Path, path: Path) -> None:
    """Incrementally remove a single deleted object's row from the index, as one short
    transaction. No-op if the index has never been built or `path` isn't an indexed type."""
    if not search_index_db_path(root).exists():
        return
    classified = _classify(root, path)
    if classified is None:
        return
    object_type, campaign, name, _archived = classified

    conn = _connect(root)
    try:
        conn.execute(
            f"DELETE FROM {SEARCH_INDEX_FTS_TABLE} WHERE object_type = ? AND campaign = ? AND name = ?",
            (object_type, campaign, name),
        )
        index_snapshot.sync(conn, root, path, delete=True)
        conn.commit()
    finally:
        conn.close()


def index_counts(root: Path) -> dict[str, int] | None:
    """Return the number of indexed items per `object_type`, or `None` if the index has never
    been built. Does not create the index file - a status check is read-only."""
    path = search_index_db_path(root)
    if not path.exists():
        return None
    conn = sqlite3.connect(path)
    try:
        rows = conn.execute(
            f"SELECT object_type, COUNT(*) FROM {SEARCH_INDEX_FTS_TABLE} GROUP BY object_type"
        ).fetchall()
        return dict(rows)
    finally:
        conn.close()


def _phrase_literal(phrase: str) -> str:
    """Wrap `phrase` as a single FTS5 phrase-query literal, so the whole input is matched
    literally and in order - any FTS5 operators embedded in it (`-`, `OR`, `*`, `"`, ...) are
    neutralized rather than interpreted as query syntax."""
    return '"' + phrase.replace('"', '""') + '"'


def search(
    root: Path,
    phrase: str,
    *,
    object_type: str | None = None,
    limit: int = SEARCH_DEFAULT_MAX_RESULTS,
    offset: int = 0,
    snippet_tokens: int = SEARCH_DEFAULT_SNIPPET_TOKENS,
    include_archived: bool = False,
) -> list[SearchHit] | None:
    """Search indexed content for `phrase`, ranked by relevance. Returns `None` if the index has
    never been built (a search is a read and must not create the index file), or the matching
    page of `SearchHit`s otherwise - possibly empty if nothing matched. Archived records are
    excluded by default; pass `include_archived=True` to include them alongside live content."""
    if not phrase.strip():
        raise EmptySearchPhraseError("Search phrase must not be empty.")
    if limit < 1:
        raise InvalidSearchQueryError(f"max_results must be at least 1, got {limit}.")
    if offset < 0:
        raise InvalidSearchQueryError(f"skip must be at least 0, got {offset}.")
    if object_type is not None and object_type not in SEARCH_INDEX_OBJECT_TYPES:
        valid = ", ".join(SEARCH_INDEX_OBJECT_TYPES)
        raise InvalidSearchQueryError(f"Unknown document type {object_type!r}; valid types are: {valid}.")
    if not (SEARCH_MIN_SNIPPET_TOKENS <= snippet_tokens <= SEARCH_MAX_SNIPPET_TOKENS):
        raise InvalidSearchQueryError(
            f"snippet_tokens must be between {SEARCH_MIN_SNIPPET_TOKENS} and {SEARCH_MAX_SNIPPET_TOKENS}, "
            f"got {snippet_tokens}."
        )

    path = search_index_db_path(root)
    if not path.exists():
        return None

    try:
        conn = _read_connection(root)
    except (sqlite3.Error, OSError) as exc:
        raise StaleIndexError(str(exc)) from exc
    try:
        _check_fresh(conn, root)
        sql = (
            "SELECT object_type, campaign, name, status, updated_on, archived, "
            f"snippet({SEARCH_INDEX_FTS_TABLE}, {_BODY_COLUMN_INDEX}, '**', '**', '...', {snippet_tokens}), "
            f"bm25({SEARCH_INDEX_FTS_TABLE}) "
            f"FROM {SEARCH_INDEX_FTS_TABLE} WHERE {SEARCH_INDEX_FTS_TABLE} MATCH ?"
        )
        params: list[object] = [_phrase_literal(phrase)]
        if object_type is not None:
            sql += " AND object_type = ?"
            params.append(object_type)
        if not include_archived:
            sql += " AND archived = 0"
        sql += f" ORDER BY bm25({SEARCH_INDEX_FTS_TABLE}) LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        rows = conn.execute(sql, params).fetchall()
        hits = [
            SearchHit(
                rank=offset + position,
                score=row[7],
                object_type=row[0],
                campaign=row[1],
                name=row[2],
                status=row[3],
                updated_on=row[4],
                archived=bool(row[5]),
                excerpt=row[6],
            )
            for position, row in enumerate(rows, start=1)
        ]
        bounded_response({"built": True, "stale": False, "hits": [asdict(hit) for hit in hits]})
        return hits
    except sqlite3.Error as exc:
        raise StaleIndexError(str(exc)) from exc
    finally:
        conn.close()
