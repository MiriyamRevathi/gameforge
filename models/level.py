"""
GameForge Level & Map Models Module.
Defines LevelConfig, TileMap, TileType, SpawnPoint, Checkpoint, Objective.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from utils.vector import Vector2D


class TileType(int, Enum):
    """Tilemap cell types."""
    EMPTY = 0
    SOLID = 1
    PLATFORM = 2
    HAZARD = 3
    LADDER = 4
    CHEST = 5
    COIN = 6
    EXIT = 7


class ObjectiveType(str, Enum):
    """Level win condition categories."""
    REACH_EXIT = "Reach Exit"
    DEFEAT_ALL_ENEMIES = "Defeat All Enemies"
    COLLECT_ITEMS = "Collect Items"
    SURVIVE_TIME = "Survive Time"


class SpawnPoint:
    """Player or enemy spawn location."""

    def __init__(
        self,
        position: Optional[Any] = None,
        entity_type: str = "Player",
        entity_name: str = "Hero"
    ) -> None:
        if isinstance(position, Vector2D):
            self.position: Vector2D = position
        elif isinstance(position, dict):
            self.position = Vector2D.from_dict(position)
        else:
            self.position = Vector2D(64.0, 400.0)
        self.entity_type: str = str(entity_type)
        self.entity_name: str = str(entity_name)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "entity_type": self.entity_type,
            "entity_name": self.entity_name,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SpawnPoint":
        if not isinstance(data, dict):
            return cls()
        return cls(
            position=data.get("position"),
            entity_type=data.get("entity_type", "Player"),
            entity_name=data.get("entity_name", "Hero"),
        )


class Checkpoint:
    """In-level save checkpoint location."""

    def __init__(
        self,
        id: str,
        position: Optional[Any] = None,
        is_activated: bool = False
    ) -> None:
        self.id: str = str(id)
        if isinstance(position, Vector2D):
            self.position: Vector2D = position
        elif isinstance(position, dict):
            self.position = Vector2D.from_dict(position)
        else:
            self.position = Vector2D(0.0, 0.0)
        self.is_activated: bool = bool(is_activated)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "position": self.position.to_dict(),
            "is_activated": self.is_activated,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Checkpoint":
        if not isinstance(data, dict):
            return cls(id="cp-1")
        return cls(
            id=data.get("id", "cp-1"),
            position=data.get("position"),
            is_activated=data.get("is_activated", False),
        )


class Objective:
    """Level objective requirement."""

    def __init__(
        self,
        description: str,
        objective_type: str = ObjectiveType.REACH_EXIT.value,
        target_count: int = 1,
        current_count: int = 0,
        is_completed: bool = False
    ) -> None:
        self.description: str = str(description)
        self.objective_type: str = str(objective_type)
        self.target_count: int = int(target_count)
        self.current_count: int = int(current_count)
        self.is_completed: bool = bool(is_completed)

    def update_progress(self, amount: int = 1) -> bool:
        self.current_count = min(self.target_count, self.current_count + amount)
        if self.current_count >= self.target_count:
            self.is_completed = True
        return self.is_completed

    def to_dict(self) -> Dict[str, Any]:
        return {
            "description": self.description,
            "objective_type": self.objective_type,
            "target_count": self.target_count,
            "current_count": self.current_count,
            "is_completed": self.is_completed,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Objective":
        if not isinstance(data, dict):
            return cls(description="Reach the exit portal")
        return cls(
            description=data.get("description", "Reach the exit portal"),
            objective_type=data.get("objective_type", ObjectiveType.REACH_EXIT.value),
            target_count=data.get("target_count", 1),
            current_count=data.get("current_count", 0),
            is_completed=data.get("is_completed", False),
        )


class TileMap:
    """2D Grid TileMap representation."""

    def __init__(
        self,
        cols: int = 32,
        rows: int = 18,
        tile_size: int = 32,
        grid_data: Optional[List[List[int]]] = None
    ) -> None:
        self.cols: int = int(cols)
        self.rows: int = int(rows)
        self.tile_size: int = int(tile_size)
        if grid_data is not None:
            self.grid_data = grid_data
        else:
            # Default ground level platforms
            self.grid_data = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
            for c in range(self.cols):
                self.grid_data[self.rows - 1][c] = TileType.SOLID.value
                self.grid_data[self.rows - 2][c] = TileType.SOLID.value

    def get_tile(self, col: int, row: int) -> int:
        if 0 <= col < self.cols and 0 <= row < self.rows:
            return self.grid_data[row][col]
        return TileType.SOLID.value  # Solid bounds wall

    def set_tile(self, col: int, row: int, tile_type: int) -> None:
        if 0 <= col < self.cols and 0 <= row < self.rows:
            self.grid_data[row][col] = int(tile_type)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cols": self.cols,
            "rows": self.rows,
            "tile_size": self.tile_size,
            "grid_data": self.grid_data,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TileMap":
        if not isinstance(data, dict):
            return cls()
        return cls(
            cols=data.get("cols", 32),
            rows=data.get("rows", 18),
            tile_size=data.get("tile_size", 32),
            grid_data=data.get("grid_data"),
        )


class LevelConfig(BaseModel):
    """Playable level configuration."""

    def __init__(
        self,
        name: str,
        level_number: int = 1,
        difficulty: str = "Medium",
        tilemap: Optional[TileMap] = None,
        player_spawn: Optional[SpawnPoint] = None,
        enemy_spawns: Optional[List[SpawnPoint]] = None,
        checkpoints: Optional[List[Checkpoint]] = None,
        objectives: Optional[List[Objective]] = None,
        is_unlocked: bool = True,
        completion_reward_exp: int = 100,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.level_number: int = int(level_number)
        self.difficulty: str = difficulty
        self.tilemap: TileMap = tilemap if tilemap else TileMap()
        self.player_spawn: SpawnPoint = player_spawn if player_spawn else SpawnPoint()
        self.enemy_spawns: List[SpawnPoint] = enemy_spawns if enemy_spawns is not None else []
        self.checkpoints: List[Checkpoint] = checkpoints if checkpoints is not None else []
        self.objectives: List[Objective] = objectives if objectives is not None else [Objective("Reach the exit portal")]
        self.is_unlocked: bool = bool(is_unlocked)
        self.completion_reward_exp: int = int(completion_reward_exp)

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "level_number": self.level_number,
            "difficulty": self.difficulty,
            "tilemap": self.tilemap.to_dict(),
            "player_spawn": self.player_spawn.to_dict(),
            "enemy_spawns": [s.to_dict() for s in self.enemy_spawns],
            "checkpoints": [c.to_dict() for c in self.checkpoints],
            "objectives": [o.to_dict() for o in self.objectives],
            "is_unlocked": self.is_unlocked,
            "completion_reward_exp": self.completion_reward_exp,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "LevelConfig":
        if not isinstance(data, dict):
            raise ValueError("LevelConfig.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Level 1: Genesis"),
            level_number=data.get("level_number", 1),
            difficulty=data.get("difficulty", "Medium"),
            tilemap=TileMap.from_dict(data.get("tilemap", {})),
            player_spawn=SpawnPoint.from_dict(data.get("player_spawn", {})),
            enemy_spawns=[SpawnPoint.from_dict(s) for s in data.get("enemy_spawns", [])],
            checkpoints=[Checkpoint.from_dict(c) for c in data.get("checkpoints", [])],
            objectives=[Objective.from_dict(o) for o in data.get("objectives", [])],
            is_unlocked=data.get("is_unlocked", True),
            completion_reward_exp=data.get("completion_reward_exp", 100),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
