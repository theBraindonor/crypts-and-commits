from dataclasses import dataclass
from importlib import resources
from pathlib import Path

from cac.core import budget, templates

_TEMPLATE_PACKAGE = "docs"
_DOC_RESOURCE_PACKAGE = "cac.core.templates.docs"


class DocNotFoundError(ValueError):
    """Raised when a named doc is not registered."""


@dataclass(frozen=True)
class DocEntry:
    name: str
    filename: str
    summary: str


_DOCS: dict[str, DocEntry] = {
    "branching-guide": DocEntry(
        name="branching-guide",
        filename="branching-guide.md",
        summary=(
            "The Branching Guide: configured planning, assignment and execution branches, "
            "number allocation and collision checks, integration, review fixes and legacy work. "
            "Read for worked Git examples; the phase workflow guides own lifecycle rules."
        ),
    ),
    "tool-reference": DocEntry(
        name="tool-reference",
        filename="tool-reference.md",
        summary=(
            "The Tool Reference: MCP tool and CLI command names, arguments, result and identity shapes, "
            "errors, response budgets, cursor continuation and short-reference grammar. "
            "Read when you need an exact contract; the phase workflows own rules and procedure."
        ),
    ),
    "workflow": DocEntry(
        name="workflow",
        filename="workflow.md",
        summary=(
            "The Workflow Index: routes procedural questions to planning-workflow or development-workflow. "
            "Use the phase guide directly when the task is known; use prime for routine orientation."
        ),
    ),
    "planning-workflow": DocEntry(
        name="planning-workflow",
        filename="planning-workflow.md",
        summary=(
            "The Planning Workflow: goals, readiness, roadmap adoption, static context, "
            "integrated rumor, quest and ruling triage, archival and planning/branch rules. "
            "Self-contained shared rules; read on demand for planning procedure."
        ),
    ),
    "development-workflow": DocEntry(
        name="development-workflow",
        filename="development-workflow.md",
        summary=(
            "The Development Workflow: campaign selection/registration, encounters, "
            "independent review, approval gates, execution, capture and review fixes. "
            "Self-contained shared rules; read on demand for development procedure."
        ),
    ),
    "wanderer-guide": DocEntry(
        name="wanderer-guide",
        filename="wanderer-guide.md",
        summary=(
            "The Wanderer Guide: setting up a wanderer's long-lived worktree, running it under per-run "
            "authorization, travel logs, quest capture with duplicate checks, cleanup, commit, push and PR, "
            "and the stop conditions. Owns wanderer procedure; read before setting up or running a wanderer."
        ),
    ),
    "migration-guide": DocEntry(
        name="migration-guide",
        filename="migration-guide.md",
        summary=(
            "The Sourcebook Migration Guide: library upgrades, Boss Edition workflow adoption, "
            "targeted local instruction updates and developer-run skill/hook redeployment, "
            "separate from schema migration and its guardrail-suspend/restore procedure. "
            "Also owns maintenance detail: bootstrap, the MCP launcher setting and the Codex patch guard. "
            "Read before upgrading an existing project, even when its schema is current."
        ),
    ),
}


def list_docs() -> list[tuple[str, str]]:
    """Return (name, summary) pairs for every registered doc, sorted by name."""
    return [(entry.name, entry.summary) for entry in sorted(_DOCS.values(), key=lambda entry: entry.name)]


def page_docs(cursor: str | None) -> budget.Page[dict[str, str]]:
    """Page `{name, summary}` doc items for CLI and MCP alike, measured as the compact JSON
    `docs_list` returns. Lists use the normal response budget; the larger docs budget applies only
    to `docs_get` bodies."""
    return budget.json_page([{"name": name, "summary": summary} for name, summary in list_docs()], cursor)


def doc_summary(name: str) -> str:
    return _entry(name).summary


def read_doc(name: str) -> str:
    """Return a registered doc's full body."""
    entry = _entry(name)
    return templates.load(_TEMPLATE_PACKAGE, entry.filename)


def doc_source_path(name: str) -> Path:
    """Return the packaged doc's real filesystem path."""
    entry = _entry(name)
    return Path(str(resources.files(_DOC_RESOURCE_PACKAGE) / entry.filename))


def _entry(name: str) -> DocEntry:
    try:
        return _DOCS[name]
    except KeyError:
        raise DocNotFoundError(f"Doc {name!r} does not exist.") from None
