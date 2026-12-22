import json
import os
import re
import warnings
from pathlib import Path

import pytest
from cac.core import config, docs

# Phase-guide size hedge (MCP-client headroom, guide size and complexity). Per developer ruling
# c014-e001-phase-guide-cap-release-gate it is a release gate, not a per-change limit: routine
# runs only warn, and guide updates are written in full without trying to stay under it. The
# pre-release `uv run nox` run sets the variable below to 1, which turns the warning into a failure.
PHASE_GUIDE_CHARACTER_CAP = 40_000
RELEASE_GATE_VARIABLE = "CAC_RELEASE_GATE"


def check_phase_guide_budget(name: str, size: int) -> None:
    if size <= PHASE_GUIDE_CHARACTER_CAP:
        return
    message = (
        f"{name} is {size:,} characters, over the {PHASE_GUIDE_CHARACTER_CAP:,}-character phase-guide "
        "release gate (ruling c014-e001-phase-guide-cap-release-gate); resolve before release."
    )
    if os.environ.get(RELEASE_GATE_VARIABLE) == "1":
        pytest.fail(message)
    warnings.warn(message, UserWarning, stacklevel=2)


def test_list_docs_returns_registered_entries() -> None:
    items = docs.list_docs()

    names = [name for name, _ in items]
    assert names == sorted(names)
    assert "workflow" in names
    assert "migration-guide" in names
    assert "branching-guide" in names
    assert "tool-reference" in names
    assert "planning-workflow" in names
    assert "development-workflow" in names
    assert "wanderer-guide" in names


@pytest.mark.parametrize("name", [name for name, _ in docs.list_docs()])
def test_registered_guide_resource_fits_response_budget(name: str) -> None:
    path = docs.doc_source_path(name)
    body = docs.read_doc(name)

    assert path.is_file()
    assert path.name == f"{name}.md"
    assert body == path.read_text(encoding="utf-8")
    assert 0 < len(body) <= config.DOCS_RESPONSE_BUDGET
    assert dict(docs.list_docs())[name] == docs.doc_summary(name)


def test_doc_summary_returns_registered_summary() -> None:
    summary = docs.doc_summary("workflow")

    assert "Workflow Index" in summary


def test_tool_reference_doc_returns_full_body() -> None:
    assert docs.read_doc("tool-reference").startswith("# Crypts and Commits Tool Reference")
    assert "Tool Reference" in docs.doc_summary("tool-reference")


@pytest.mark.parametrize("name", [name for name, _ in docs.list_docs() if "workflow" in name])
def test_workflows_leave_contracts_to_tool_reference_with_headroom(name: str) -> None:
    body = docs.read_doc(name)

    assert "(tool-reference.md)" in body
    check_phase_guide_budget(name, len(body))


# nox sets the variable for the whole run, so each case states the value it needs.
@pytest.mark.parametrize("gate", [None, "1"])
def test_phase_guide_within_budget_passes_quietly(gate: str | None, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(RELEASE_GATE_VARIABLE, raising=False)
    if gate is not None:
        monkeypatch.setenv(RELEASE_GATE_VARIABLE, gate)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        check_phase_guide_budget("guide", PHASE_GUIDE_CHARACTER_CAP)


def test_phase_guide_over_budget_only_warns_in_routine_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(RELEASE_GATE_VARIABLE, raising=False)
    with pytest.warns(UserWarning, match="guide is 40,001 characters, over the 40,000-character"):
        check_phase_guide_budget("guide", PHASE_GUIDE_CHARACTER_CAP + 1)


def test_phase_guide_over_budget_fails_under_the_release_gate(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(RELEASE_GATE_VARIABLE, "1")
    with pytest.raises(pytest.fail.Exception, match="guide is 40,001 characters, over the 40,000-character"):
        check_phase_guide_budget("guide", PHASE_GUIDE_CHARACTER_CAP + 1)


@pytest.mark.parametrize("name", ["workflow", "planning-workflow", "development-workflow", "tool-reference"])
def test_paired_docs_ship_no_repository_campaign_or_encounter_names(name: str) -> None:
    body = docs.read_doc(name)

    # e000 is the reserved "no encounter" marker in ruling names, not a repository encounter.
    assert re.search(r"(?<!\w)(?!e000)[ce]0\d\d(?!\w)|boss-edition", body) is None


def test_doc_summary_missing_raises() -> None:
    with pytest.raises(docs.DocNotFoundError):
        docs.doc_summary("missing")


def test_read_doc_returns_full_body() -> None:
    body = docs.read_doc("workflow")

    assert body.startswith("# Crypts and Commits Workflow Index")


def test_read_doc_missing_raises() -> None:
    with pytest.raises(docs.DocNotFoundError):
        docs.read_doc("missing")


def test_doc_source_path_points_at_real_file() -> None:
    path = docs.doc_source_path("workflow")

    assert isinstance(path, Path)
    assert path.name == "workflow.md"
    assert path.is_file()


def test_doc_source_path_missing_raises() -> None:
    with pytest.raises(docs.DocNotFoundError):
        docs.doc_source_path("missing")


def test_migration_guide_doc_summary_returns_registered_summary() -> None:
    summary = docs.doc_summary("migration-guide")

    assert "Migration Guide" in summary


def test_migration_guide_doc_returns_full_body() -> None:
    body = docs.read_doc("migration-guide")

    assert body.startswith("# Crypts and Commits Sourcebook Migration Guide")
    assert "Current sourcebook schema version: 1" in body
    assert "guardrail" in body


def test_migration_guide_owns_the_maintenance_detail_planning_points_to() -> None:
    guide = docs.read_doc("migration-guide")
    planning = docs.read_doc("planning-workflow")

    section = re.search(r"^## Bootstrap and deployed guardrails\n(.*?)(?=^## )", guide, re.MULTILINE | re.DOTALL)
    assert section is not None
    for heading in ("### Bootstrap", "### MCP launcher setting", "### Codex patch guard"):
        assert heading in section.group(1), heading
        assert heading not in planning, heading
    maintenance = re.search(r"^### Maintenance\n(.*?)(?=^## )", planning, re.MULTILINE | re.DOTALL)
    assert maintenance is not None
    assert "(migration-guide.md)" in maintenance.group(1)


def test_migration_guide_files_notes_under_the_release_that_shipped_them() -> None:
    guide = docs.read_doc("migration-guide")

    def section(heading: str) -> str:
        found = re.search(rf"^{re.escape(heading)}\n(.*?)(?=^#{{2,3}} )", guide, re.MULTILINE | re.DOTALL)
        assert found is not None, heading
        return found.group(1)

    for tool in ("quest_*", "wanderer_*", "travel_*", "wanderer-guide"):
        assert tool in section("### Upgrading from 0.4.0 to 0.5.0"), tool
        assert tool not in section("### Upgrading from 0.3.0 to 0.4.0"), tool
    # A named current release in the general instructions goes stale at the next one.
    assert re.search(r"\b\d+\.\d+\.\d+\b", section("## Library upgrade and workflow adoption")) is None


@pytest.mark.parametrize("name", ["branching-guide", "migration-guide"])
def test_supporting_guides_describe_rulings(name: str) -> None:
    body = docs.read_doc(name)

    assert "ruling_create" in body
    if name == "migration-guide":
        assert "Rulings are additive within schema version 1." in body


@pytest.mark.parametrize("name", [name for name, _ in docs.list_docs()])
def test_guides_never_narrow_canonize_to_lore(name: str) -> None:
    body = " ".join(docs.read_doc(name).split())  # catch phrases broken across wrapped lines

    assert "rulings into lore" not in body
    assert "name no lore records" not in body


def test_development_workflow_describes_encounter_handoffs_for_both_flavors() -> None:
    body = docs.read_doc("development-workflow")

    assert "## Codex encounter handoffs" not in body
    section = re.search(r"^## Encounter handoffs\n\n(.*?)(?=^## )", body, re.MULTILINE | re.DOTALL)
    assert section is not None
    text = " ".join(section.group(1).split())
    assert "Both `campaign-manager` skill flavors (Claude Code and Codex) add two conversational reports" in text
    assert "Keep your proposed response distinct from the reviewer's recommendation" in text
    assert "your proposed response to every finding and note" in text
    assert "your own overall recommendation with its reason" in text


def test_development_workflow_review_flow_requires_main_thread_response() -> None:
    body = docs.read_doc("development-workflow")

    section = re.search(r"^### Review flow\n\n(.*?)(?=^## )", body, re.MULTILINE | re.DOTALL)
    assert section is not None
    text = " ".join(section.group(1).split())
    assert "After every review outcome, including PASS-WITH-NOTES with PROCEED" in text
    assert "proposes one response to every finding and note, with a reason" in text
    assert "change the draft, handle it during execution, record a rumor or ruling, or defer it to planning" in text
    assert "its own overall recommendation for the encounter" in text
    assert "Only PASS-WITH-NOTES with PROCEED with no proposed draft change moves automatically to reviewed" in text
    assert "declines a draft change the agent proposed after PROCEED" in text
    assert "each response proposed to handle during execution, as a message" in text


def test_phase_workflows_preserve_the_shared_authorization_exception() -> None:
    paragraphs = []
    for name in ("planning-workflow", "development-workflow"):
        body = docs.read_doc(name)
        paragraph = re.search(r"^## Actions not separately gated\n\n(.*?)(?=\n\n)", body, re.MULTILINE | re.DOTALL)
        assert paragraph is not None, name
        text = " ".join(paragraph.group(1).split())
        for rule in ("draft-to-reviewed", "ruling capture", "campaign transitions", "lore, region and world edits"):
            assert rule in text.lower(), (name, rule)
        assert "subject to the authorization rules" in text
        assert "PASS-WITH-NOTES with PROCEED and no proposed draft change" in text
        assert "unchanged passing draft, or an explicit reasoned REJECT override" in text
        assert "Other review outcomes leave the encounter in draft for the developer's decision" in text
        assert "Agent planning and campaign workflow" in text
        assert "## Agent planning and campaign workflow" in body
        paragraphs.append(text)
    assert paragraphs[0] == paragraphs[1]


def test_workflow_index_routes_to_self_contained_phase_guides() -> None:
    body = docs.read_doc("workflow")
    for name in ("planning-workflow", "development-workflow"):
        assert f"({name}.md)" in body
        assert f'docs_get("{name}")' in body
    assert "## Encounter" not in body
    assert "## Bosses" not in body


def test_page_docs_measures_compact_json_items_after_reserving_envelope(monkeypatch: pytest.MonkeyPatch) -> None:
    items = [{"name": name, "summary": summary} for name, summary in docs.list_docs()]
    encoded = [len(json.dumps(item, ensure_ascii=False, separators=(",", ":"))) + 1 for item in items]
    reserve = len(json.dumps({"items": [], "next_cursor": str(len(items))}, separators=(",", ":")))
    monkeypatch.setattr("cac.core.config.RESPONSE_BUDGET", reserve + encoded[0] + encoded[1])

    first = docs.page_docs(None)

    assert first.items == items[:2]
    assert first.next_cursor == "2"
    monkeypatch.setattr("cac.core.config.RESPONSE_BUDGET", reserve + encoded[0] + encoded[1] - 1)
    assert docs.page_docs(None).items == items[:1]
