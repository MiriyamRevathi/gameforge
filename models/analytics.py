"""
GameForge Analytics & Telemetry Models Module.
Defines SessionTelemetry, LevelPerformance, EnemyDefeatMetric, DeathMetric.
"""

from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from utils.vector import Vector2D


class SessionTelemetry(BaseModel):
    """Play session telemetry data."""

    def __init__(
        self,
        project_id: str,
        player_name: str = "Anonymous Player",
        duration_seconds: float = 0.0,
        score: int = 0,
        completed_level: bool = False,
        death_count: int = 0,
        enemies_killed: int = 0,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.project_id: str = project_id
        self.player_name: str = player_name
        self.duration_seconds: float = float(duration_seconds)
        self.score: int = int(score)
        self.completed_level: bool = bool(completed_level)
        self.death_count: int = int(death_count)
        self.enemies_killed: int = int(enemies_killed)

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "project_id": self.project_id,
            "player_name": self.player_name,
            "duration_seconds": self.duration_seconds,
            "score": self.score,
            "completed_level": self.completed_level,
            "death_count": self.death_count,
            "enemies_killed": self.enemies_killed,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SessionTelemetry":
        if not isinstance(data, dict):
            raise ValueError("SessionTelemetry.from_dict requires a dictionary.")
        return cls(
            project_id=data.get("project_id", "proj-1"),
            player_name=data.get("player_name", "Anonymous Player"),
            duration_seconds=data.get("duration_seconds", 0.0),
            score=data.get("score", 0),
            completed_level=data.get("completed_level", False),
            death_count=data.get("death_count", 0),
            enemies_killed=data.get("enemies_killed", 0),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class LevelPerformance:
    """Aggregated stats for a specific level."""

    def __init__(
        self,
        level_id: str,
        level_name: str,
        total_plays: int = 0,
        total_clears: int = 0,
        avg_completion_time: float = 0.0,
        total_deaths: int = 0
    ) -> None:
        self.level_id: str = level_id
        self.level_name: str = level_name
        self.total_plays: int = int(total_plays)
        self.total_clears: int = int(total_clears)
        self.avg_completion_time: float = float(avg_completion_time)
        self.total_deaths: int = int(total_deaths)

    def clear_rate(self) -> float:
        if self.total_plays == 0:
            return 0.0
        return (self.total_clears / self.total_plays) * 100.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "level_id": self.level_id,
            "level_name": self.level_name,
            "total_plays": self.total_plays,
            "total_clears": self.total_clears,
            "avg_completion_time": self.avg_completion_time,
            "total_deaths": self.total_deaths,
            "clear_rate": self.clear_rate(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "LevelPerformance":
        if not isinstance(data, dict):
            return cls("level-1", "Level 1")
        return cls(
            level_id=data.get("level_id", "level-1"),
            level_name=data.get("level_name", "Level 1"),
            total_plays=data.get("total_plays", 0),
            total_clears=data.get("total_clears", 0),
            avg_completion_time=data.get("avg_completion_time", 0.0),
            total_deaths=data.get("total_deaths", 0),
        )


class EnemyDefeatMetric:
    """Tracks defeat stats for specific enemy types."""

    def __init__(self, enemy_type: str, total_defeated: int = 0, damage_inflicted: int = 0) -> None:
        self.enemy_type: str = enemy_type
        self.total_defeated: int = int(total_defeated)
        self.damage_inflicted: int = int(damage_inflicted)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "enemy_type": self.enemy_type,
            "total_defeated": self.total_defeated,
            "damage_inflicted": self.damage_inflicted,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnemyDefeatMetric":
        if not isinstance(data, dict):
            return cls("Basic")
        return cls(
            enemy_type=data.get("enemy_type", "Basic"),
            total_defeated=data.get("total_defeated", 0),
            damage_inflicted=data.get("damage_inflicted", 0),
        )


class DeathMetric:
    """Tracks death coordinates for level heatmaps."""

    def __init__(
        self,
        level_id: str,
        position: Optional[Vector2D] = None,
        cause: str = "Enemy Attack"
    ) -> None:
        self.level_id: str = level_id
        self.position: Vector2D = position if position else Vector2D(0.0, 0.0)
        self.cause: str = cause

    def to_dict(self) -> Dict[str, Any]:
        return {
            "level_id": self.level_id,
            "position": self.position.to_dict(),
            "cause": self.cause,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DeathMetric":
        if not isinstance(data, dict):
            return cls("level-1")
        return cls(
            level_id=data.get("level_id", "level-1"),
            position=Vector2D.from_dict(data.get("position", {})),
            cause=data.get("cause", "Enemy Attack"),
        )
