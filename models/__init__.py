"""
GameForge Models Package.
Imports and exposes all domain models and enums.
"""

from models.base_model import BaseModel
from models.project import (
    Project,
    ProjectSettings,
    ProjectCanvasConfig,
    PlayerConfig,
    WorldConfig,
    Genre,
    Difficulty,
)
from models.player import (
    PlayerState,
    PlayerStats,
    PlayerMovement,
    PlayerAttributes,
)
from models.enemy import (
    EnemyState,
    EnemyType,
    EnemyAIState,
    EnemyStats,
    EnemyPatrolNode,
    BossPhase,
)
from models.combat import (
    CombatRequest,
    CombatResult,
    DamageType,
    AttackType,
    HitBox,
    CombatStats,
)
from models.item import (
    Item,
    Weapon,
    Armor,
    Consumable,
    Collectible,
    InventorySlot,
    ItemType,
    ItemRarity,
    EquipmentSlot,
)
from models.level import (
    LevelConfig,
    TileMap,
    SpawnPoint,
    Checkpoint,
    Objective,
    TileType,
    ObjectiveType,
)
from models.quest import (
    Quest,
    QuestReward,
    ObjectiveProgress,
    QuestType,
    QuestState,
)
from models.achievement import (
    Achievement,
    AchievementProgress,
    AchievementCategory,
    AchievementTrigger,
)
from models.save_state import (
    SaveFile,
    SaveMetadata,
    GameProgressData,
    SaveBackup,
)
from models.analytics import (
    SessionTelemetry,
    LevelPerformance,
    EnemyDefeatMetric,
    DeathMetric,
)
from models.admin import (
    AdminAuditLog,
    SystemHealth,
    DiagnosticReport,
    AdminSettings,
)

__all__ = [
    "BaseModel",
    "Project",
    "ProjectSettings",
    "ProjectCanvasConfig",
    "PlayerConfig",
    "WorldConfig",
    "Genre",
    "Difficulty",
    "PlayerState",
    "PlayerStats",
    "PlayerMovement",
    "PlayerAttributes",
    "EnemyState",
    "EnemyType",
    "EnemyAIState",
    "EnemyStats",
    "EnemyPatrolNode",
    "BossPhase",
    "CombatRequest",
    "CombatResult",
    "DamageType",
    "AttackType",
    "HitBox",
    "CombatStats",
    "Item",
    "Weapon",
    "Armor",
    "Consumable",
    "Collectible",
    "InventorySlot",
    "ItemType",
    "ItemRarity",
    "EquipmentSlot",
    "LevelConfig",
    "TileMap",
    "SpawnPoint",
    "Checkpoint",
    "Objective",
    "TileType",
    "ObjectiveType",
    "Quest",
    "QuestReward",
    "ObjectiveProgress",
    "QuestType",
    "QuestState",
    "Achievement",
    "AchievementProgress",
    "AchievementCategory",
    "AchievementTrigger",
    "SaveFile",
    "SaveMetadata",
    "GameProgressData",
    "SaveBackup",
    "SessionTelemetry",
    "LevelPerformance",
    "EnemyDefeatMetric",
    "DeathMetric",
    "AdminAuditLog",
    "SystemHealth",
    "DiagnosticReport",
    "AdminSettings",
]
