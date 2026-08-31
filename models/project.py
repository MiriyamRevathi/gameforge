"""
GameForge Project Models Module.
Defines Project, ProjectSettings, ProjectCanvasConfig, PlayerConfig, WorldConfig, Genre, Difficulty.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from utils.security_utils import SecurityUtils


class Genre(str, Enum):
    """Supported game genres."""
    PLATFORMER = "Platformer"
    ACTION_RPG = "Action RPG"
    DUNGEON_CRAWLER = "Dungeon Crawler"
    SHOOTER = "Shooter"
    SURVIVAL = "Survival"


class Difficulty(str, Enum):
    """Game difficulty settings."""
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"
    NIGHTMARE = "Nightmare"


class ProjectCanvasConfig:
    """Configuration for HTML5 Canvas dimensions and frame rate."""

    def __init__(
        self,
        width: int = 1024,
        height: int = 576,
        target_fps: int = 60,
        background_color: str = "#0f172a",
        grid_enabled: bool = True,
        tile_size: int = 32
    ) -> None:
        self.width: int = int(width)
        self.height: int = int(height)
        self.target_fps: int = int(target_fps)
        self.background_color: str = str(background_color)
        self.grid_enabled: bool = bool(grid_enabled)
        self.tile_size: int = int(tile_size)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "width": self.width,
            "height": self.height,
            "target_fps": self.target_fps,
            "background_color": self.background_color,
            "grid_enabled": self.grid_enabled,
            "tile_size": self.tile_size,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ProjectCanvasConfig":
        if not isinstance(data, dict):
            return cls()
        return cls(
            width=data.get("width", 1024),
            height=data.get("height", 576),
            target_fps=data.get("target_fps", 60),
            background_color=data.get("background_color", "#0f172a"),
            grid_enabled=data.get("grid_enabled", True),
            tile_size=data.get("tile_size", 32),
        )


class PlayerConfig:
    """Initial player configuration attributes."""

    def __init__(
        self,
        base_health: int = 100,
        base_stamina: int = 100,
        move_speed: float = 200.0,
        jump_force: float = 450.0,
        starting_lives: int = 3,
        starting_level: int = 1,
        color: str = "#6366f1"
    ) -> None:
        self.base_health: int = int(base_health)
        self.base_stamina: int = int(base_stamina)
        self.move_speed: float = float(move_speed)
        self.jump_force: float = float(jump_force)
        self.starting_lives: int = int(starting_lives)
        self.starting_level: int = int(starting_level)
        self.color: str = str(color)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "base_health": self.base_health,
            "base_stamina": self.base_stamina,
            "move_speed": self.move_speed,
            "jump_force": self.jump_force,
            "starting_lives": self.starting_lives,
            "starting_level": self.starting_level,
            "color": self.color,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerConfig":
        if not isinstance(data, dict):
            return cls()
        return cls(
            base_health=data.get("base_health", 100),
            base_stamina=data.get("base_stamina", 100),
            move_speed=data.get("move_speed", 200.0),
            jump_force=data.get("jump_force", 450.0),
            starting_lives=data.get("starting_lives", 3),
            starting_level=data.get("starting_level", 1),
            color=data.get("color", "#6366f1"),
        )


class WorldConfig:
    """World physics and environmental settings."""

    def __init__(
        self,
        gravity: float = 980.0,
        friction: float = 0.85,
        air_resistance: float = 0.98,
        time_scale: float = 1.0,
        day_night_cycle: bool = False,
        weather_effects: bool = False
    ) -> None:
        self.gravity: float = float(gravity)
        self.friction: float = float(friction)
        self.air_resistance: float = float(air_resistance)
        self.time_scale: float = float(time_scale)
        self.day_night_cycle: bool = bool(day_night_cycle)
        self.weather_effects: bool = bool(weather_effects)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "gravity": self.gravity,
            "friction": self.friction,
            "air_resistance": self.air_resistance,
            "time_scale": self.time_scale,
            "day_night_cycle": self.day_night_cycle,
            "weather_effects": self.weather_effects,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "WorldConfig":
        if not isinstance(data, dict):
            return cls()
        return cls(
            gravity=data.get("gravity", 980.0),
            friction=data.get("friction", 0.85),
            air_resistance=data.get("air_resistance", 0.98),
            time_scale=data.get("time_scale", 1.0),
            day_night_cycle=data.get("day_night_cycle", False),
            weather_effects=data.get("weather_effects", False),
        )


class ProjectSettings:
    """Wrapper for all project settings."""

    def __init__(
        self,
        canvas: Optional[ProjectCanvasConfig] = None,
        player: Optional[PlayerConfig] = None,
        world: Optional[WorldConfig] = None,
        genre: str = Genre.ACTION_RPG.value,
        difficulty: str = Difficulty.MEDIUM.value
    ) -> None:
        self.canvas: ProjectCanvasConfig = canvas if canvas else ProjectCanvasConfig()
        self.player: PlayerConfig = player if player else PlayerConfig()
        self.world: WorldConfig = world if world else WorldConfig()
        self.genre: str = genre
        self.difficulty: str = difficulty

    def to_dict(self) -> Dict[str, Any]:
        return {
            "canvas": self.canvas.to_dict(),
            "player": self.player.to_dict(),
            "world": self.world.to_dict(),
            "genre": self.genre,
            "difficulty": self.difficulty,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ProjectSettings":
        if not isinstance(data, dict):
            return cls()
        return cls(
            canvas=ProjectCanvasConfig.from_dict(data.get("canvas", {})),
            player=PlayerConfig.from_dict(data.get("player", {})),
            world=WorldConfig.from_dict(data.get("world", {})),
            genre=data.get("genre", Genre.ACTION_RPG.value),
            difficulty=data.get("difficulty", Difficulty.MEDIUM.value),
        )


class Project(BaseModel):
    """Main GameForge Project model."""

    def __init__(
        self,
        name: str,
        description: str = "",
        author: str = "Developer",
        version: str = "1.0.0",
        settings: Optional[ProjectSettings] = None,
        level_ids: Optional[List[str]] = None,
        active_level_id: Optional[str] = None,
        published: bool = False,
        play_count: int = 0,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.description: str = description
        self.author: str = author
        self.version: str = version
        self.settings: ProjectSettings = settings if settings else ProjectSettings()
        self.level_ids: List[str] = level_ids if level_ids is not None else []
        self.active_level_id: Optional[str] = active_level_id
        self.published: bool = published
        self.play_count: int = play_count

    def add_level(self, level_id: str) -> None:
        """Add a level ID to project."""
        if level_id not in self.level_ids:
            self.level_ids.append(level_id)
            if not self.active_level_id:
                self.active_level_id = level_id
            self.update_timestamp()

    def remove_level(self, level_id: str) -> None:
        """Remove a level ID from project."""
        if level_id in self.level_ids:
            self.level_ids.remove(level_id)
            if self.active_level_id == level_id:
                self.active_level_id = self.level_ids[0] if self.level_ids else None
            self.update_timestamp()

    def increment_play_count(self) -> None:
        """Increment play count by 1."""
        self.play_count += 1
        self.update_timestamp()

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "description": self.description,
            "author": self.author,
            "version": self.version,
            "settings": self.settings.to_dict(),
            "level_ids": self.level_ids,
            "active_level_id": self.active_level_id,
            "published": self.published,
            "play_count": self.play_count,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Project":
        if not isinstance(data, dict):
            raise ValueError("Project.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Untitled Project"),
            description=data.get("description", ""),
            author=data.get("author", "Developer"),
            version=data.get("version", "1.0.0"),
            settings=ProjectSettings.from_dict(data.get("settings", {})),
            level_ids=data.get("level_ids", []),
            active_level_id=data.get("active_level_id"),
            published=data.get("published", False),
            play_count=data.get("play_count", 0),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
