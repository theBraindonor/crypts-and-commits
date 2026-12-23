import re

SOURCEBOOK_DIR_NAME = ".sourcebook"
LORE_DIR_NAME = "lore"
REGION_DIR_NAME = "region"
CAMPAIGN_DIR_NAME = "campaigns"
ENCOUNTER_DIR_NAME = "encounters"
BOSS_DIR_NAME = "bosses"
RUMOR_DIR_NAME = "rumors"
RULING_DIR_NAME = "rulings"
QUEST_DIR_NAME = "quests"
WANDERER_DIR_NAME = "wanderers"
# Travels live only under the archive: archive/travels/<name>.md.
TRAVEL_DIR_NAME = "travels"
BOSS_STATUSES = ("proposed", "available", "withdrawn", "vanquished")
DEFAULT_BOSS_STATUS = "proposed"
RUMOR_STATUSES = ("open", "promoted", "dismissed")
DEFAULT_RUMOR_STATUS = "open"
QUEST_STATUSES = ("open", "promoted", "dismissed")
DEFAULT_QUEST_STATUS = "open"
# A quest's optional run_commit: an abbreviated or full SHA-1/SHA-256 git hash, stored lowercase.
RUN_COMMIT_PATTERN = re.compile(r"^[0-9A-Fa-f]{7,64}$")
RULING_STATUSES = ("recorded", "canonized", "noted")
DEFAULT_RULING_STATUS = "recorded"
# Rulings are canonical-only cNNN-eNNN-slug names; they never take part in numbered short references.
RULING_NAME_PATTERN = re.compile(r"^c([0-9]{3,})-e([0-9]{3,})-([A-Za-z0-9_.-]+)$")
BOSS_NUMBER_PATTERN = re.compile(r"^b([0-9]+)-.+$")
SHORT_REFERENCE_PATTERN = re.compile(r"^([bcerq])([0-9]{3,})$")
NUMBERED_NAME_PATTERN = re.compile(r"^([bcerq])([0-9]+)-.+$")
NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+$")
RESERVED_NAMES = frozenset({".", ".."})
WORLD_FILE_NAME = "world.md"
WORLD_BRANCH_DEFAULTS = {"merge_target_branch": "main", "planning_branch": "planning"}
SCHEMA_VERSION_KEY = "schema_version"
SOURCEBOOK_SCHEMA_VERSION = 1
MCP_CONFIG_FILE_NAME = ".mcp.json"
CLAUDE_SETTINGS_FILE_NAME = ".claude/settings.json"
CODEX_CONFIG_FILE_NAME = ".codex/config.toml"
CLAUDE_SKILLS_DIR_NAME = ".claude/skills"
CODEX_SKILLS_DIR_NAME = ".agents/skills"
SKILL_FILE_NAME = "SKILL.md"
SKILL_NAMES = ("world-manager", "world-planner", "campaign-manager", "wanderer")
MCP_SERVER_NAME = "crypts-and-commits"
CAC_MCP_SCRIPT_NAME = "cac-mcp"
# World setting naming how the MCP server is launched; absent until bootstrap resolves it.
MCP_LAUNCHER_KEY = "mcp_launcher"
MCP_LAUNCHER_UV = "uv"
MCP_LAUNCHER_PDM = "pdm"
MCP_LAUNCHER_BINARY = "binary"
MCP_LAUNCHERS = (MCP_LAUNCHER_UV, MCP_LAUNCHER_PDM, MCP_LAUNCHER_BINARY)
# Environment variables a package manager sets for the process it runs.
UV_RUN_ENV_VARS = ("UV_RUN_RECURSION_DEPTH",)
PDM_RUN_ENV_VARS = ("PDM_RUN_CWD", "PDM_PROJECT_ROOT")
SUMMARY_KEY = "summary"
SUMMARY_MAX_LENGTH = 500
WANDERER_MEMORY_MAX_LENGTH = 1000
CREATED_BY_KEY = "created_by"
CREATED_ON_KEY = "created_on"
UPDATED_BY_KEY = "updated_by"
UPDATED_ON_KEY = "updated_on"
RESPONSE_BUDGET = 20_000
DOCS_RESPONSE_BUDGET = 64_000
CAMPAIGN_STATUSES = ("draft", "open", "paused", "completed", "abandoned")
DEFAULT_CAMPAIGN_STATUS = "draft"
ENCOUNTER_STATUSES = ("draft", "reviewed", "open", "completed", "abandoned")
DEFAULT_ENCOUNTER_STATUS = "draft"
ENCOUNTER_KIND_KEY = "kind"
ENCOUNTER_KINDS = ("scripted", "unscripted")
DEFAULT_ENCOUNTER_KIND = "scripted"
SEARCH_INDEX_DIR_NAME = ".index"
SEARCH_INDEX_DB_NAME = "sourcebook.db"
SEARCH_INDEX_FTS_TABLE = "sourcebook_fts"
SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER = "encounter"
SEARCH_INDEX_OBJECT_TYPE_WORLD = "world"
SEARCH_INDEX_OBJECT_TYPE_LORE = "lore"
SEARCH_INDEX_OBJECT_TYPE_REGION = "region"
SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN = "campaign"
SEARCH_INDEX_OBJECT_TYPE_BOSS = "boss"
SEARCH_INDEX_OBJECT_TYPE_RUMOR = "rumor"
SEARCH_INDEX_OBJECT_TYPE_RULING = "ruling"
SEARCH_INDEX_OBJECT_TYPE_QUEST = "quest"
SEARCH_INDEX_OBJECT_TYPE_WANDERER = "wanderer"
SEARCH_INDEX_OBJECT_TYPE_TRAVEL = "travel"
SEARCH_INDEX_OBJECT_TYPES = (
    SEARCH_INDEX_OBJECT_TYPE_BOSS,
    SEARCH_INDEX_OBJECT_TYPE_ENCOUNTER,
    SEARCH_INDEX_OBJECT_TYPE_WORLD,
    SEARCH_INDEX_OBJECT_TYPE_LORE,
    SEARCH_INDEX_OBJECT_TYPE_REGION,
    SEARCH_INDEX_OBJECT_TYPE_CAMPAIGN,
    SEARCH_INDEX_OBJECT_TYPE_RUMOR,
    SEARCH_INDEX_OBJECT_TYPE_RULING,
    SEARCH_INDEX_OBJECT_TYPE_QUEST,
    SEARCH_INDEX_OBJECT_TYPE_WANDERER,
    SEARCH_INDEX_OBJECT_TYPE_TRAVEL,
)
SEARCH_DEFAULT_MAX_RESULTS = 10
SEARCH_DEFAULT_SNIPPET_TOKENS = 20
SEARCH_MIN_SNIPPET_TOKENS = 1
SEARCH_MAX_SNIPPET_TOKENS = 64
SEARCH_INDEX_BUSY_TIMEOUT_MS = 5000
ARCHIVE_DIR_NAME = "archive"
ARCHIVED_KEY = "archived"
# Set by campaign reactivation and never cleared; absent reads as False.
REACTIVATED_KEY = "reactivated"
