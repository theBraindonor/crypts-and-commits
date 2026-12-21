import subprocess
from pathlib import Path
from typing import Any

from cac.core.config import RUN_COMMIT_PATTERN


class GitIdentityError(RuntimeError):
    """Raised when the current git user.name cannot be resolved."""


class InvalidRunCommitError(ValueError):
    """Raised when a run commit is not a 7-64 character hexadecimal git hash."""


def normalize_run_commit(value: Any, record: str) -> str:
    """Return a run commit stored lowercase; its format is checked, its existence never is."""
    if not isinstance(value, str) or not RUN_COMMIT_PATTERN.fullmatch(value):
        raise InvalidRunCommitError(
            f"A {record} run commit must be a 7-64 character hexadecimal git hash; got {value!r}."
        )
    return value.lower()


def current_git_user(root: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "config", "user.name"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
            stdin=subprocess.DEVNULL,
        )
    except FileNotFoundError as exc:
        raise GitIdentityError("git is not installed or not on PATH; cannot resolve the current git user.") from exc

    name = result.stdout.strip()
    if result.returncode != 0 or not name:
        raise GitIdentityError(
            "git user.name is not configured; run 'git config user.name \"Your Name\"' "
            "(locally or --global) before touching an encounter."
        )
    return name
