"""
GameForge Level Service Module.
Handles level CRUD, custom tilemap saving, and level progression logic.
"""

from typing import Any, Dict, List, Optional
from models.level import LevelConfig, TileMap
from repositories.level_repository import LevelRepository
from utils.logging_utils import GameLogger


class LevelService:
    """Service layer for levels and tilemap editing."""

    def __init__(self) -> None:
        self.level_repo: LevelRepository = LevelRepository()

    def get_all_levels(self) -> List[LevelConfig]:
        """Return all levels sorted by level number."""
        return self.level_repo.sort_by_level_number()

    def get_level_by_id(self, level_id: str) -> Optional[LevelConfig]:
        """Retrieve single level by ID."""
        return self.level_repo.get_by_id(level_id)

    def save_level_config(self, level: LevelConfig) -> LevelConfig:
        """Save level configuration and tilemap."""
        saved = self.level_repo.save(level)
        GameLogger.info(f"Saved level '{saved.name}' (ID: {saved.id})", category="LEVEL")
        return saved

    def create_custom_level(self, name: str, cols: int = 32, rows: int = 18) -> LevelConfig:
        """Create a blank custom level with tilemap."""
        tilemap = TileMap(cols=cols, rows=rows)
        count = self.level_repo.count() + 1
        level = LevelConfig(
            name=name,
            level_number=count,
            tilemap=tilemap,
        )
        return self.save_level_config(level)
