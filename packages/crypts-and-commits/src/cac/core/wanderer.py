"""Wanderers: region-like definitions of tightly scoped, mostly autonomous workloads.

A wanderer is bounded to one or more existing regions, which dictate where it may wander. The
link is recorded only on the wanderer, like an encounter's `regions`. Wanderers are created,
updated and deleted like regions and are never archived. A new wanderer starts disabled.
An optional memory holds short notes from one run to the next; only `set_memory` changes it.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import frontmatter

from cac.core import budget, frontmatter_utils, templates
from cac.core import region as region_core
from cac.core.config import (
    NAME_PATTERN,
    RESERVED_NAMES,
    SUMMARY_KEY,
    WANDERER_DIR_NAME,
    WANDERER_MEMORY_MAX_LENGTH,
)
from cac.core.frontmatter_utils import (
    SummaryTooLongError,
    set_summary_attribute,
    summary_or_placeholder,
    toggle_list_attribute,
    write_post,
)
from cac.core.paths import sourcebook_dir

__all__ = ["SummaryTooLongError"]  # re-exported so the CLI can catch it alongside wanderer errors

_TEMPLATE_PACKAGE = "sourcebook"
_TEMPLATE_FILENAME = "wanderer.md"
ENABLED_KEY = "enabled"
REGIONS_KEY = "regions"
MEMORY_KEY = "memory"


class InvalidWandererNameError(ValueError):
    """Raised when a wanderer name contains characters other than letters, numbers, underscores, hyphens and periods."""


class WandererNotFoundError(FileNotFoundError):
    """Raised when a named wanderer file does not exist."""


class WandererAlreadyExistsError(FileExistsError):
    """Raised when a named wanderer file already exists."""


class WandererRegionRequiredError(ValueError):
    """Raised when a wanderer would be left without any region."""


class MemoryTooLongError(ValueError):
    """Raised when a wanderer's memory exceeds the maximum allowed length."""


@dataclass(frozen=True)
class Wanderer:
    name: str
    enabled: bool
    regions: list[str]
    body: str


def wanderer_dir(root: Path) -> Path:
    return sourcebook_dir(root) / WANDERER_DIR_NAME


def validate_name(name: str) -> None:
    if not NAME_PATTERN.fullmatch(name) or name in RESERVED_NAMES:
        raise InvalidWandererNameError(
            f"Wanderer name {name!r} is invalid: only letters, numbers, underscores, hyphens, and periods are "
            "allowed (and the name cannot be '.' or '..')."
        )


def exists(root: Path, name: str) -> bool:
    validate_name(name)
    return (wanderer_dir(root) / f"{name}.md").exists()


def list_wanderers(root: Path) -> list[str]:
    directory = wanderer_dir(root)
    if not directory.is_dir():
        return []
    return sorted(path.stem for path in directory.glob("*.md"))


def page_wanderers(root: Path, cursor: str | None) -> budget.Page[str]:
    """Page wanderer names for CLI and MCP alike, measured as the compact JSON `wanderer_list` returns."""
    return budget.json_page(list_wanderers(root), cursor)


def template_body() -> str:
    return frontmatter.loads(templates.load(_TEMPLATE_PACKAGE, _TEMPLATE_FILENAME)).content


def read_wanderer(root: Path, name: str) -> Wanderer:
    post = frontmatter.load(_existing_wanderer_path(root, name))
    return _to_wanderer(post, name)


def read_metadata(root: Path, name: str) -> tuple[dict[str, Any], str]:
    post = frontmatter.load(_existing_wanderer_path(root, name))
    return dict(post.metadata), post.content


def create_wanderer(root: Path, name: str, body: str, summary: str, regions: list[str]) -> Path:
    """Create a disabled wanderer bounded to one or more existing regions, writing the body and its
    summary together."""
    path = _wanderer_path(root, name)
    if path.exists():
        raise WandererAlreadyExistsError(f"Wanderer {name!r} already exists.")
    unique = sorted(set(regions or []))
    if not unique:
        raise WandererRegionRequiredError(f"Wanderer {name!r} needs at least one region to wander.")
    for region_name in unique:
        _require_region(root, region_name)
    post = frontmatter.loads(templates.load(_TEMPLATE_PACKAGE, _TEMPLATE_FILENAME))
    post["name"] = name
    post[ENABLED_KEY] = False
    post[REGIONS_KEY] = unique
    post.content = body
    set_summary_attribute(post, summary)
    frontmatter_utils.stamp_created(post, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    write_post(root, path, post)
    return path


def update_wanderer(root: Path, name: str, body: str, summary: str) -> Path:
    """Replace a wanderer's body and summary together; an over-cap summary aborts the write."""
    path = _existing_wanderer_path(root, name)
    post = frontmatter.load(path)
    post.content = body
    set_summary_attribute(post, summary)
    frontmatter_utils.stamp_updated(post, root)
    write_post(root, path, post)
    return path


def delete_wanderer(root: Path, name: str) -> Path:
    """Delete a wanderer file. No record links to a wanderer (quests name one only as free text)."""
    return frontmatter_utils.delete_post(root, _existing_wanderer_path(root, name))


def set_enabled(root: Path, name: str, enabled: bool) -> Wanderer:
    path = _existing_wanderer_path(root, name)
    post = frontmatter.load(path)
    post[ENABLED_KEY] = enabled
    frontmatter_utils.stamp_updated(post, root)
    write_post(root, path, post)
    return _to_wanderer(post, name)


def read_memory(root: Path, name: str) -> str | None:
    """Return this wanderer's stored memory, or None when it has none."""
    return frontmatter.load(_existing_wanderer_path(root, name)).get(MEMORY_KEY) or None


def set_memory(root: Path, name: str, memory: str) -> str | None:
    """Replace a wanderer's whole memory and return what is stored; blank text clears it.

    Line endings are normalized and surrounding whitespace is dropped before the length check. An over-cap memory aborts the write,
    and a request that changes nothing leaves the record untouched.
    """
    path = _existing_wanderer_path(root, name)
    memory = memory.replace("\r\n", "\n")
    text = memory.strip()
    if len(text) > WANDERER_MEMORY_MAX_LENGTH:
        raise MemoryTooLongError(
            f"Memory is {len(text)} characters, which exceeds the maximum of {WANDERER_MEMORY_MAX_LENGTH}. "
            "Keep only short notes for the next run; findings belong in quests and history in travels."
        )
    post = frontmatter.load(path)
    if text == (post.get(MEMORY_KEY) or ""):
        return text or None
    if text:
        post[MEMORY_KEY] = text
    else:
        del post[MEMORY_KEY]
    frontmatter_utils.stamp_updated(post, root)
    write_post(root, path, post)
    return text or None


def assign_region(root: Path, name: str, region_name: str) -> Wanderer:
    """Add a region the wanderer may wander; recorded only on the wanderer. Already present is a no-op."""
    path = _existing_wanderer_path(root, name)
    _require_region(root, region_name)
    post = frontmatter.load(path)
    if region_name in (post.get(REGIONS_KEY) or []):
        return _to_wanderer(post, name)
    toggle_list_attribute(post, REGIONS_KEY, add=region_name)
    frontmatter_utils.stamp_updated(post, root)
    write_post(root, path, post)
    return _to_wanderer(post, name)


def unassign_region(root: Path, name: str, region_name: str) -> Wanderer:
    """Remove a region from the wanderer. Absent is a no-op; removing the last region is refused."""
    path = _existing_wanderer_path(root, name)
    region_core.validate_name(region_name)
    post = frontmatter.load(path)
    current = list(post.get(REGIONS_KEY) or [])
    if region_name not in current:
        return _to_wanderer(post, name)
    if len(current) == 1:
        raise WandererRegionRequiredError(
            f"Cannot unassign region {region_name!r}: it is the only region of wanderer {name!r}, and a "
            "wanderer needs at least one region to wander. Assign another region first."
        )
    toggle_list_attribute(post, REGIONS_KEY, remove=region_name)
    frontmatter_utils.stamp_updated(post, root)
    write_post(root, path, post)
    return _to_wanderer(post, name)


def read_summary(root: Path, name: str) -> str:
    """Return this wanderer's stored summary, or a placeholder message when none is set."""
    return summary_or_placeholder(frontmatter.load(_existing_wanderer_path(root, name)))


def get_payload(root: Path, name: str) -> dict[str, Any]:
    """The unbudgeted wanderer_get result shared by CLI and MCP; callers fit it with budget.fit_response."""
    metadata, body = read_metadata(root, name)
    metadata.pop(SUMMARY_KEY, None)
    return {"metadata": metadata, "summary": read_summary(root, name), "body": body}


def _require_region(root: Path, region_name: str) -> None:
    if not region_core.exists(root, region_name):
        raise region_core.RegionNotFoundError(f"Region {region_name!r} does not exist.")


def _to_wanderer(post: frontmatter.Post, name: str) -> Wanderer:
    return Wanderer(
        name=post.get("name", name),
        enabled=bool(post.get(ENABLED_KEY, False)),
        regions=list(post.get(REGIONS_KEY) or []),
        body=post.content,
    )


def _wanderer_path(root: Path, name: str) -> Path:
    validate_name(name)
    return wanderer_dir(root) / f"{name}.md"


def _existing_wanderer_path(root: Path, name: str) -> Path:
    path = _wanderer_path(root, name)
    if not path.exists():
        raise WandererNotFoundError(f"Wanderer {name!r} does not exist.")
    return path
