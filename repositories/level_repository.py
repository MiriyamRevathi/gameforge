"""
GameForge Level Repository Module.
Handles persistent storage for LevelConfig entities.
"""

from typing import List, Optional
from config import Config
from models.level import LevelConfig
from repositories.base_repository import BaseRepository


class LevelRepository(BaseRepository[LevelConfig]):
    """Repository for managing LevelConfig entities."""

    def __init__(self) -> None:
        super().__init__(Config.LEVELS_DIR, LevelConfig)

    def get_unlocked_levels(self) -> List[LevelConfig]:
        """Return list of unlocked levels."""
        return [lvl for lvl in self.get_all() if lvl.is_unlocked]

    def get_by_difficulty(self, difficulty: str) -> List[LevelConfig]:
        """Return levels matching a specific difficulty level."""
        return [lvl for lvl in self.get_all() if lvl.difficulty.lower() == difficulty.lower()]

    def sort_by_level_number(self) -> List[LevelConfig]:
        """Return levels sorted by level_number."""
        return sorted(self.get_all(), key=lambda l: l.level_number)
