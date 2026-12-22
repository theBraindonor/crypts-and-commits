from datetime import UTC, datetime
from pathlib import Path

import frontmatter
import pytest
from cac.core import boss, campaign, config, frontmatter_utils, quest, references, search_index, world

SHA1 = "0123456789abcdef0123456789abcdef01234567"
LATER = datetime(2026, 8, 1, 9, 30, tzinfo=UTC)


@pytest.fixture(autouse=True)
def seed(tmp_path):
    world.initialize_world(tmp_path)


def create(root, name="q001-gap", body="[mutant] café 🐉", summary="Summary", origin="Mutation run", **run):
    return quest.create_quest(root, name, body, summary, origin, **run)


def goal(root, name="b001-goal", *, available=False):
    boss.create_boss(root, name, "Goal", "Summary")
    if available:
        boss.make_available(root, name)
    return boss.boss_path(root, name)


def metadata(root, name="q001-gap"):
    return quest.read_metadata(root, name)[0]


def test_create_stores_fields_at_the_root_quests_directory(tmp_path):
    path = create(tmp_path)
    assert path == tmp_path / ".sourcebook" / "quests" / "q001-gap.md"
    meta, body = quest.read_metadata(tmp_path, "q001-gap")
    assert body == "[mutant] café 🐉"
    assert meta["status"] == "open"
    assert (meta["origin"], meta["summary"]) == ("Mutation run", "Summary")
    assert meta["wanderer"] is None and meta["run_commit"] is None and meta["run_log"] is None
    assert meta["boss"] is None and meta["resolution"] is None
    assert meta["history"] == [] and meta["archived"] is False
    assert meta["created_by"] == "John Hoff"


def test_template_body_is_empty():
    assert quest.template_body() == ""


def test_create_stores_run_details(tmp_path):
    create(tmp_path, wanderer="mutation-tester", run_commit=SHA1.upper(), run_log="mutation run 2026-12-20")
    meta = metadata(tmp_path)
    assert meta["wanderer"] == "mutation-tester"
    assert meta["run_commit"] == SHA1
    assert meta["run_log"] == "mutation run 2026-12-20"


@pytest.mark.parametrize("value", ["abc1234", "ABCDEF0", SHA1, "a" * 64])
def test_run_commit_accepts_abbreviated_and_full_hashes(tmp_path, value):
    create(tmp_path, run_commit=value)
    assert metadata(tmp_path)["run_commit"] == value.lower()


@pytest.mark.parametrize("value", ["abc123", "a" * 65, "g123456", "abc 1234", "", 1234567])
def test_run_commit_rejects_non_hashes_without_writing(tmp_path, value):
    with pytest.raises(quest.QuestError, match="run commit"):
        create(tmp_path, run_commit=value)
    assert not quest.quest_dir(tmp_path).exists()


@pytest.mark.parametrize("field", ["wanderer", "run_log"])
@pytest.mark.parametrize("value", ["", "  ", 7])
def test_blank_optional_run_text_is_rejected(tmp_path, field, value):
    with pytest.raises(quest.QuestError):
        create(tmp_path, **{field: value})
    assert not quest.quest_dir(tmp_path).exists()


@pytest.mark.parametrize(
    ("summary", "origin"), [("", "Origin"), ("  ", "Origin"), ("Summary", ""), ("Summary", " \n"), ("x" * 501, "O")]
)
def test_create_requires_summary_and_origin(tmp_path, summary, origin):
    with pytest.raises(ValueError):
        create(tmp_path, summary=summary, origin=origin)
    assert not quest.quest_dir(tmp_path).exists()


@pytest.mark.parametrize("name", [".", "..", "../escape", "a/b", ""])
def test_invalid_names_do_not_create_storage(tmp_path, name):
    with pytest.raises(quest.QuestError):
        create(tmp_path, name=name)
    assert not quest.quest_dir(tmp_path).exists()


def test_duplicate_names_are_rejected_live_or_archived(tmp_path):
    create(tmp_path)
    with pytest.raises(quest.QuestAlreadyExistsError):
        create(tmp_path)
    quest.dismiss(tmp_path, "q001-gap", "No")
    quest.archive_quest(tmp_path, "q001-gap")
    with pytest.raises(quest.QuestAlreadyExistsError):
        create(tmp_path)


def test_update_replaces_everything_together_only_while_open(tmp_path):
    create(tmp_path, wanderer="w", run_commit=SHA1, run_log="log")
    quest.update_quest(tmp_path, "q001-gap", "New body", "New summary", "New origin", wanderer="w2")
    meta, body = quest.read_metadata(tmp_path, "q001-gap")
    assert (body, meta["summary"], meta["origin"]) == ("New body", "New summary", "New origin")
    # Omitted run details are cleared: update is a full replacement.
    assert (meta["wanderer"], meta["run_commit"], meta["run_log"]) == ("w2", None, None)
    before = quest.quest_path(tmp_path, "q001-gap").read_bytes()
    with pytest.raises(ValueError):
        quest.update_quest(tmp_path, "q001-gap", "Body", "Summary", "Origin", run_commit="nothex!")
    assert quest.quest_path(tmp_path, "q001-gap").read_bytes() == before
    quest.dismiss(tmp_path, "q001-gap", "No")
    before = quest.quest_path(tmp_path, "q001-gap").read_bytes()
    with pytest.raises(quest.QuestError, match="open"):
        quest.update_quest(tmp_path, "q001-gap", "Body", "Summary", "Origin")
    assert quest.quest_path(tmp_path, "q001-gap").read_bytes() == before


@pytest.mark.parametrize("message", [None, "", "  ", "Matches the goal"])
def test_promote_links_only_the_quest_and_accepts_short_boss_refs(tmp_path, message):
    boss_path = goal(tmp_path)
    before = boss_path.read_bytes()
    create(tmp_path)
    quest.promote(tmp_path, "q001-gap", "b001", message)
    meta = metadata(tmp_path)
    assert meta["status"] == "promoted" and meta["boss"] == "b001-goal"
    stored = message if message and message.strip() else None
    assert meta["resolution"] == stored
    assert meta["history"] == [{"action": "promote", "message": stored, "by": "John Hoff", "on": meta["updated_on"]}]
    assert boss_path.read_bytes() == before


def test_many_quests_may_promote_to_one_boss(tmp_path):
    boss_path = goal(tmp_path, available=True)
    before = boss_path.read_bytes()
    for name in ("q001-one", "q002-two", "q003-three"):
        create(tmp_path, name)
        quest.promote(tmp_path, name, "b001-goal")
    assert quest.list_quests(tmp_path, status="promoted") == ["q001-one", "q002-two", "q003-three"]
    assert boss_path.read_bytes() == before


@pytest.mark.parametrize("state", ["assigned", "withdrawn", "vanquished", "archived"])
def test_promote_refuses_bosses_that_are_not_unassigned_proposed_or_available(tmp_path, state):
    goal(tmp_path, available=True)
    if state == "assigned":
        boss.assign_campaign(tmp_path, "b001-goal", "c001-work", "Tactics")
    elif state in ("withdrawn", "archived"):
        boss.withdraw(tmp_path, "b001-goal")
        if state == "archived":
            boss.archive_boss(tmp_path, "b001-goal")
    else:
        boss.assign_campaign(tmp_path, "b001-goal", "c001-work", "Tactics")
        campaign.open_campaign(tmp_path, "c001-work")
        campaign.complete_campaign(tmp_path, "c001-work", "Done")
    path = create(tmp_path)
    before = path.read_bytes()
    with pytest.raises(quest.QuestError, match="unassigned"):
        quest.promote(tmp_path, "q001-gap", "b001-goal")
    assert path.read_bytes() == before


def test_promote_refuses_missing_bosses_and_non_open_quests(tmp_path):
    create(tmp_path)
    with pytest.raises(boss.BossNotFoundError):
        quest.promote(tmp_path, "q001-gap", "b404")
    goal(tmp_path)
    quest.dismiss(tmp_path, "q001-gap", "No")
    with pytest.raises(quest.QuestError, match="open"):
        quest.promote(tmp_path, "q001-gap", "b001-goal")


@pytest.mark.parametrize("message", [None, "", "  "])
def test_dismiss_and_reopen_require_messages(tmp_path, message):
    create(tmp_path)
    with pytest.raises(quest.QuestError, match="dismissal reason"):
        quest.dismiss(tmp_path, "q001-gap", message)
    quest.dismiss(tmp_path, "q001-gap", "Out of scope")
    with pytest.raises(quest.QuestError, match="reopen message"):
        quest.reopen(tmp_path, "q001-gap", message)


def test_reopen_clears_link_and_keeps_history_and_run_details(tmp_path):
    goal(tmp_path)
    create(tmp_path, wanderer="w", run_commit=SHA1)
    quest.promote(tmp_path, "q001-gap", "b001-goal", "Linked")
    quest.reopen(tmp_path, "q001-gap", "Wrong goal")
    meta = metadata(tmp_path)
    assert meta["status"] == "open" and meta["boss"] is None and meta["resolution"] is None
    assert (meta["wanderer"], meta["run_commit"]) == ("w", SHA1)
    quest.dismiss(tmp_path, "q001-gap", "Not now")
    actions = [(entry["action"], entry["message"]) for entry in metadata(tmp_path)["history"]]
    assert actions == [("promote", "Linked"), ("reopen", "Wrong goal"), ("dismiss", "Not now")]
    assert metadata(tmp_path)["resolution"] == "Not now"


def test_reopen_refuses_open_quests(tmp_path):
    create(tmp_path)
    with pytest.raises(quest.QuestError):
        quest.reopen(tmp_path, "q001-gap", "Already open")


def test_archive_requires_a_resolved_quest_and_keeps_it_readable(tmp_path):
    path = create(tmp_path)
    with pytest.raises(quest.QuestError, match="open"):
        quest.archive_quest(tmp_path, "q001-gap")
    quest.dismiss(tmp_path, "q001-gap", "No")
    destination = quest.archive_quest(tmp_path, "q001-gap")
    assert destination == quest.quest_dir(tmp_path, archived=True) / "q001-gap.md"
    assert not path.exists()
    assert metadata(tmp_path)["archived"] is True
    assert quest.list_quests(tmp_path) == []
    assert quest.list_quests(tmp_path, include_archived=True) == ["q001-gap"]
    assert references.Inventory(tmp_path).resolve("quest", "q001") == "q001-gap"
    for operation in (
        lambda: quest.reopen(tmp_path, "q001-gap", "Back"),
        lambda: quest.archive_quest(tmp_path, "q001-gap"),
        lambda: quest.update_quest(tmp_path, "q001-gap", "B", "S", "O"),
        lambda: quest.renumber(tmp_path, "q001-gap", "q002-gap"),
    ):
        with pytest.raises(quest.QuestError):
            operation()


def test_promoted_quests_archive(tmp_path):
    goal(tmp_path)
    create(tmp_path)
    quest.promote(tmp_path, "q001-gap", "b001-goal")
    quest.archive_quest(tmp_path, "q001-gap")
    assert metadata(tmp_path)["archived"] is True and metadata(tmp_path)["boss"] == "b001-goal"


def test_there_is_no_delete():
    assert not [name for name in dir(quest) if "delete" in name.lower()]


@pytest.mark.parametrize("dismissed", [False, True])
def test_renumber_open_and_dismissed_quests(tmp_path, dismissed):
    create(tmp_path, wanderer="w", run_commit=SHA1, run_log="log")
    if dismissed:
        quest.dismiss(tmp_path, "q001-gap", "No")
    before = metadata(tmp_path)
    old = quest.quest_path(tmp_path, "q001-gap")
    new = quest.renumber(tmp_path, "q001-gap", "q002-gap")
    assert not old.exists() and new == quest.quest_dir(tmp_path) / "q002-gap.md"
    after = metadata(tmp_path, "q002-gap")
    assert after["name"] == "q002-gap"
    unchanged = {key for key in before if key not in ("name", "updated_by", "updated_on")}
    assert {key: after[key] for key in unchanged} == {key: before[key] for key in unchanged}
    assert quest.read_metadata(tmp_path, "q002-gap")[1] == "[mutant] café 🐉"


def test_renumber_refuses_promoted_and_taken_names(tmp_path):
    goal(tmp_path)
    create(tmp_path)
    create(tmp_path, "q002-other")
    with pytest.raises(quest.QuestAlreadyExistsError):
        quest.renumber(tmp_path, "q001-gap", "q002-other")
    quest.promote(tmp_path, "q001-gap", "b001-goal")
    with pytest.raises(quest.QuestError, match="settled"):
        quest.renumber(tmp_path, "q001-gap", "q003-gap")
    quest.reopen(tmp_path, "q001-gap", "Renumber first")
    quest.renumber(tmp_path, "q001-gap", "q003-gap")
    quest.dismiss(tmp_path, "q002-other", "No")
    quest.archive_quest(tmp_path, "q002-other")
    with pytest.raises(quest.QuestAlreadyExistsError):
        quest.renumber(tmp_path, "q003-gap", "q002-other")


def test_list_status_filter_and_invalid_status(tmp_path):
    goal(tmp_path)
    for name in ("q001-a", "q002-b", "q003-c"):
        create(tmp_path, name)
    quest.promote(tmp_path, "q001-a", "b001-goal")
    quest.dismiss(tmp_path, "q002-b", "No")
    assert quest.list_quests(tmp_path, status="open") == ["q003-c"]
    assert quest.list_quests(tmp_path, status="dismissed") == ["q002-b"]
    quest.archive_quest(tmp_path, "q002-b")
    assert quest.list_quests(tmp_path, status="dismissed") == []
    assert quest.list_quests(tmp_path, include_archived=True, status="dismissed") == ["q002-b"]
    with pytest.raises(quest.QuestError, match="Unknown quest status"):
        quest.list_quests(tmp_path, status="closed")


def test_short_references_resolve_live_archived_and_reject_ambiguity(tmp_path):
    create(tmp_path)
    inventory = references.Inventory(tmp_path)
    assert inventory.resolve("quest", "q001") == "q001-gap"
    assert inventory.identity("quest", "q001-gap") == {"canonical": "q001-gap", "short": "q001", "reason": None}
    create(tmp_path, "q001-collision")
    with pytest.raises(references.AmbiguousReferenceError):
        references.Inventory(tmp_path).resolve("quest", "q001")
    assert references.Inventory(tmp_path).resolve("quest", "q001-collision") == "q001-collision"
    with pytest.raises(quest.QuestNotFoundError):
        references.Inventory(tmp_path).resolve("quest", "q404")
    with pytest.raises(references.ReferenceError):
        references.Inventory(tmp_path).resolve("quest", "r001")


def test_get_payload_separates_summary(tmp_path):
    create(tmp_path, wanderer="w")
    payload = quest.get_payload(tmp_path, "q001-gap")
    assert payload["summary"] == "Summary" and payload["body"] == "[mutant] café 🐉"
    assert "summary" not in payload["metadata"] and payload["metadata"]["wanderer"] == "w"


def test_index_rows_follow_every_write_and_stay_fresh(tmp_path):
    goal(tmp_path)
    search_index.rebuild_index(tmp_path)
    create(tmp_path, origin="nightly-sweep", wanderer="mutation-tester", run_commit=SHA1, run_log="sweep-log-7")
    assert search_index.status(tmp_path)["freshness"] == "fresh"
    for phrase in ("nightly-sweep", "mutation-tester", SHA1, "sweep-log-7"):
        hits = search_index.search(tmp_path, phrase, object_type="quest")
        assert [(hit.name, hit.status) for hit in hits] == [("q001-gap", "open")], phrase
    quest.renumber(tmp_path, "q001-gap", "q002-gap")
    quest.promote(tmp_path, "q002-gap", "b001-goal")
    hits = search_index.search(tmp_path, "nightly-sweep", object_type="quest")
    assert [(hit.name, hit.status) for hit in hits] == [("q002-gap", "promoted")]
    assert search_index.search(tmp_path, "nightly-sweep", object_type="rumor") == []
    quest.archive_quest(tmp_path, "q002-gap")
    assert search_index.search(tmp_path, "nightly-sweep", object_type="quest") == []
    archived = search_index.search(tmp_path, "nightly-sweep", object_type="quest", include_archived=True)
    assert [(hit.name, hit.archived) for hit in archived] == [("q002-gap", True)]
    assert search_index.status(tmp_path)["freshness"] == "fresh"
    assert search_index.rebuild_index(tmp_path) == search_index.rebuild_index(tmp_path)
    assert search_index.index_counts(tmp_path)["quest"] == 1


def test_existing_index_without_quests_stays_fresh(tmp_path):
    search_index.rebuild_index(tmp_path)
    assert search_index.status(tmp_path)["freshness"] == "fresh"
    assert "quest" not in search_index.index_counts(tmp_path)


def test_failed_renumber_recovers_files_and_index(tmp_path, monkeypatch):
    search_index.rebuild_index(tmp_path)
    old = create(tmp_path)
    before = old.read_bytes()

    def fail(root, path):
        raise OSError("simulated failure")

    monkeypatch.setattr(frontmatter_utils, "delete_post", fail)
    with pytest.raises(OSError, match="simulated"):
        quest.renumber(tmp_path, "q001-gap", "q002-gap")
    assert old.read_bytes() == before
    assert not (quest.quest_dir(tmp_path) / "q002-gap.md").exists()
    assert search_index.status(tmp_path)["freshness"] == "fresh"
    assert [hit.name for hit in search_index.search(tmp_path, "Mutation", object_type="quest")] == ["q001-gap"]


@pytest.mark.parametrize(
    "damage",
    [
        {"status": "closed"},
        {"name": "other"},
        {"archived": True},
        {"boss": "b001-goal"},
        {"history": [{"action": "promote"}]},
        {"run_commit": "not-a-hash"},
        {"run_commit": SHA1.upper()},
        {"wanderer": ""},
        {"run_log": 12},
    ],
)
def test_inconsistent_metadata_is_rejected(tmp_path, damage):
    path = create(tmp_path)
    post = frontmatter.load(path)
    post.metadata.update(damage)
    path.write_text(frontmatter.dumps(post), encoding="utf-8")
    with pytest.raises(quest.QuestError):
        quest.read_metadata(tmp_path, "q001-gap")


def test_requires_bootstrapped_world(tmp_path):
    world.world_path(tmp_path).unlink()
    with pytest.raises(world.WorldNotFoundError):
        create(tmp_path)


def test_quest_statuses_and_directory_configuration():
    assert config.QUEST_STATUSES == ("open", "promoted", "dismissed")
    assert config.DEFAULT_QUEST_STATUS == "open"
    assert config.QUEST_DIR_NAME == "quests"
    assert config.SEARCH_INDEX_OBJECT_TYPE_QUEST in config.SEARCH_INDEX_OBJECT_TYPES


def edit_metadata(root, name, **changes):
    path = quest.quest_path(root, name)
    post = frontmatter.load(path)
    post.metadata.update(changes)
    path.write_text(frontmatter.dumps(post), encoding="utf-8")


def archive_beside_live_copy(root):
    live = create(root)
    quest.dismiss(root, "q001-gap", "No")
    archived = quest.archive_quest(root, "q001-gap")
    live.write_bytes(archived.read_bytes())


def test_reading_refuses_a_name_both_live_and_archived(tmp_path):
    archive_beside_live_copy(tmp_path)
    # The copy also has an archive flag mismatch, so the message shows which guard refused it.
    with pytest.raises(quest.QuestError, match="is ambiguous"):
        quest.read_metadata(tmp_path, "q001-gap")


@pytest.mark.parametrize("include_archived", [False, True])
def test_list_refuses_live_archive_overlap(tmp_path, include_archived):
    archive_beside_live_copy(tmp_path)
    with pytest.raises(quest.QuestError, match="Ambiguous live/archive"):
        quest.list_quests(tmp_path, include_archived=include_archived)


def test_archived_record_flagged_unarchived_is_rejected(tmp_path):
    create(tmp_path)
    quest.dismiss(tmp_path, "q001-gap", "No")
    quest.archive_quest(tmp_path, "q001-gap")
    edit_metadata(tmp_path, "q001-gap", archived=False)
    with pytest.raises(quest.QuestError, match="archive flag/location mismatch"):
        quest.read_metadata(tmp_path, "q001-gap")


@pytest.mark.parametrize("linked", [None, ""])
def test_promoted_record_without_a_boss_is_rejected(tmp_path, linked):
    goal(tmp_path)
    create(tmp_path)
    quest.promote(tmp_path, "q001-gap", "b001-goal")
    edit_metadata(tmp_path, "q001-gap", boss=linked)
    with pytest.raises(quest.QuestError, match="boss metadata inconsistent"):
        quest.read_metadata(tmp_path, "q001-gap")


def test_dismiss_refuses_promoted_quests(tmp_path):
    goal(tmp_path)
    path = create(tmp_path)
    quest.promote(tmp_path, "q001-gap", "b001-goal")
    before = path.read_bytes()
    with pytest.raises(quest.QuestError, match="requires unarchived status"):
        quest.dismiss(tmp_path, "q001-gap", "No")
    assert path.read_bytes() == before


def test_dismiss_refuses_dismissed_quests(tmp_path):
    path = create(tmp_path)
    quest.dismiss(tmp_path, "q001-gap", "No")
    before = path.read_bytes()
    with pytest.raises(quest.QuestError, match="requires unarchived status"):
        quest.dismiss(tmp_path, "q001-gap", "Another reason")
    assert path.read_bytes() == before


def test_promote_refuses_promoted_quests(tmp_path):
    goal(tmp_path)
    goal(tmp_path, "b002-other")
    path = create(tmp_path)
    quest.promote(tmp_path, "q001-gap", "b001-goal", "First")
    before = path.read_bytes()
    with pytest.raises(quest.QuestError, match="requires unarchived status"):
        quest.promote(tmp_path, "q001-gap", "b002-other", "Second")
    assert path.read_bytes() == before


@pytest.mark.parametrize(
    ("operation", "name", "resolved"),
    [
        (lambda root: quest.update_quest(root, "q001-gap", "Body", "Summary", "Origin"), "q001-gap", False),
        (lambda root: quest.renumber(root, "q001-gap", "q002-gap"), "q002-gap", False),
        (lambda root: quest.archive_quest(root, "q001-gap"), "q001-gap", True),
    ],
    ids=["update", "renumber", "archive"],
)
def test_edits_refresh_the_updated_stamps(tmp_path, identity, operation, name, resolved):
    create(tmp_path)
    if resolved:
        quest.dismiss(tmp_path, "q001-gap", "No")
    # Resolving also stamps the record, so the identity changes only now.
    identity(user="Second User", when=LATER)
    operation(tmp_path)
    meta = metadata(tmp_path, name)
    assert (meta["updated_by"], meta["updated_on"]) == ("Second User", frontmatter_utils.format_timestamp(LATER))
    assert meta["created_by"] == "John Hoff"


def test_failed_archive_recovers_files_and_index(tmp_path, monkeypatch):
    search_index.rebuild_index(tmp_path)
    live = create(tmp_path)
    quest.dismiss(tmp_path, "q001-gap", "No")
    before = live.read_bytes()
    unlink = Path.unlink

    def fail_for_live(self, *args, **kwargs):
        # Recovery must still be able to delete the archived copy.
        if self == live:
            raise OSError("simulated failure")
        unlink(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", fail_for_live)
    with pytest.raises(OSError, match="simulated"):
        quest.archive_quest(tmp_path, "q001-gap")
    assert live.read_bytes() == before
    assert not (quest.quest_dir(tmp_path, archived=True) / live.name).exists()
    assert search_index.status(tmp_path)["freshness"] == "fresh"
    hits = search_index.search(tmp_path, "Mutation", object_type="quest")
    assert [(hit.name, hit.archived) for hit in hits] == [("q001-gap", False)]


def test_list_ignores_files_that_are_not_markdown(tmp_path):
    path = create(tmp_path)
    path.with_name("notes.txt").write_text("Not a record", encoding="utf-8")
    assert quest.list_quests(tmp_path) == ["q001-gap"]
    assert quest.list_quests(tmp_path, status="open") == ["q001-gap"]


def test_archive_inclusive_list_is_in_name_order(tmp_path):
    names = ["q001-a", "q002-b", "q003-c"]
    for name in names:
        create(tmp_path, name)
    quest.dismiss(tmp_path, names[0], "No")
    quest.archive_quest(tmp_path, names[0])
    assert quest.list_quests(tmp_path, include_archived=True) == names
