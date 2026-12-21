"""Travels: append-only run logs of wanderer runs, stored directly in the archive.

A wanderer's driving skill starts a travel once and then logs progress to it. Core owns the name
(`<wanderer>-<UTC start timestamp>`) and the log formatting, so callers never edit files. Travels
have no update, delete, archive or finish operation: a travel's outcome is the quests whose
`run_log` names it.
"""

from pathlib import Path
from typing import Any

import frontmatter

from cac.core import budget, frontmatter_utils, git_utils
from cac.core import wanderer as wanderer_core
from cac.core.config import ARCHIVE_DIR_NAME, ARCHIVED_KEY, NAME_PATTERN, RESERVED_NAMES, TRAVEL_DIR_NAME
from cac.core.frontmatter_utils import write_post
from cac.core.git_utils import InvalidRunCommitError
from cac.core.paths import sourcebook_dir

__all__ = ["InvalidRunCommitError"]  # re-exported so the CLI can catch it alongside travel errors

LOG_SECTION = "Log"
NAME_TIMESTAMP_FORMAT = "%Y%m%dT%H%M%SZ"
WANDERER_KEY = "wanderer"
RUN_COMMIT_KEY = "run_commit"


class InvalidTravelNameError(ValueError):
    """Raised when a travel name contains characters other than letters, numbers, underscores, hyphens and periods."""


class TravelNotFoundError(FileNotFoundError):
    """Raised when a named travel does not exist."""


class TravelAlreadyExistsError(FileExistsError):
    """Raised when the same wanderer starts a second travel within the same second."""


class WandererNotEnabledError(ValueError):
    """Raised when a travel is started for a disabled wanderer."""


class EmptyTravelMessageError(ValueError):
    """Raised when a progress entry has no text."""


def travel_dir(root: Path) -> Path:
    return sourcebook_dir(root) / ARCHIVE_DIR_NAME / TRAVEL_DIR_NAME


def validate_name(name: str) -> None:
    if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name) or name in RESERVED_NAMES:
        raise InvalidTravelNameError(
            f"Travel name {name!r} is invalid: only letters, numbers, underscores, hyphens, and periods are "
            "allowed (and the name cannot be '.' or '..')."
        )


def list_travels(root: Path, wanderer: str | None = None) -> list[str]:
    """Travel names sorted by name, optionally only those whose `wanderer` matches (it need not exist)."""
    directory = travel_dir(root)
    if not directory.is_dir():
        return []
    names = sorted(path.stem for path in directory.glob("*.md"))
    if wanderer is None:
        return names
    return [name for name in names if frontmatter.load(directory / f"{name}.md").get(WANDERER_KEY) == wanderer]


def page_travels(root: Path, cursor: str | None, wanderer: str | None = None) -> budget.Page[str]:
    """Page travel names for CLI and MCP alike, measured as the compact JSON `travel_list` returns."""
    return budget.json_page(list_travels(root, wanderer), cursor)


def read_metadata(root: Path, name: str) -> tuple[dict[str, Any], str]:
    post = frontmatter.load(_existing_travel_path(root, name))
    return dict(post.metadata), post.content


def get_payload(root: Path, name: str) -> dict[str, Any]:
    """The unbudgeted travel_get result shared by CLI and MCP; callers fit it with budget.fit_response."""
    metadata, body = read_metadata(root, name)
    return {"metadata": metadata, "body": body}


def start_travel(root: Path, wanderer: str, run_commit: str, message: str | None = None) -> str:
    """Start a travel for an enabled wanderer, writing its first `Started` log entry; returns its name."""
    record = wanderer_core.read_wanderer(root, wanderer)
    if not record.enabled:
        raise WandererNotEnabledError(f"Wanderer {wanderer!r} is disabled; enable it before starting a travel.")
    commit = git_utils.normalize_run_commit(run_commit, "travel")
    text = _optional_message(message) or f"Wanderer {wanderer} set out from commit {commit}."

    started = frontmatter_utils.utcnow()
    name = f"{wanderer}-{started.strftime(NAME_TIMESTAMP_FORMAT)}"
    path = _travel_path(root, name)
    if path.exists():
        raise TravelAlreadyExistsError(
            f"Travel {name!r} already exists: wanderer {wanderer!r} already started a travel this second."
        )

    post = frontmatter.Post(f"# Travel: {name}\n")
    post["name"] = name
    post[WANDERER_KEY] = wanderer
    post[RUN_COMMIT_KEY] = commit
    post[ARCHIVED_KEY] = True
    user = frontmatter_utils.stamp_created(post, root)
    frontmatter_utils.append_log_entry(post, section=LOG_SECTION, heading="Started", message=text, user=user)
    path.parent.mkdir(parents=True, exist_ok=True)
    write_post(root, path, post)
    return name


def log_progress(root: Path, name: str, message: str) -> Path:
    """Append a `Progress` entry to a travel's log. Works even if its wanderer was since disabled or deleted."""
    text = _optional_message(message)
    if text is None:
        raise EmptyTravelMessageError("A nonblank progress message is required.")
    path = _existing_travel_path(root, name)
    post = frontmatter.load(path)
    user = frontmatter_utils.stamp_updated(post, root)
    frontmatter_utils.append_log_entry(post, section=LOG_SECTION, heading="Progress", message=text, user=user)
    write_post(root, path, post)
    return path


def to_dict(root: Path, name: str) -> dict[str, Any]:
    """The `{name, wanderer, run_commit, body}` result travel_start and travel_log return."""
    metadata, body = read_metadata(root, name)
    return {
        "name": metadata.get("name", name),
        "wanderer": metadata.get(WANDERER_KEY),
        "run_commit": metadata.get(RUN_COMMIT_KEY),
        "body": body,
    }


def _optional_message(message: str | None) -> str | None:
    if message is None:
        return None
    if not isinstance(message, str) or not message.strip():
        return None
    return message


def _travel_path(root: Path, name: str) -> Path:
    validate_name(name)
    return travel_dir(root) / f"{name}.md"


def _existing_travel_path(root: Path, name: str) -> Path:
    path = _travel_path(root, name)
    if not path.exists():
        raise TravelNotFoundError(f"Travel {name!r} does not exist.")
    return path
