"""
GameForge Level Manager Module.
Handles level objective evaluation, completion state checking, checkpoint tracking, and reward calculation.
"""

from typing import Any, Dict, List, Optional
from models.level import LevelConfig, Objective, Checkpoint
from models.player import PlayerState
from utils.logging_utils import GameLogger


class LevelManager:
    """Manages active level objectives and completion conditions."""

    def __init__(self, level: Optional[LevelConfig] = None) -> None:
        self.level: LevelConfig = level if level else LevelConfig(name="Genesis")
        self.completion_time_seconds: float = 0.0

    def update(self, delta_time: float) -> None:
        """Update level timer."""
        self.completion_time_seconds += delta_time

    def is_level_complete(self) -> bool:
        """Return True if all mandatory objectives are completed."""
        return all(obj.is_completed for obj in self.level.objectives)

    def activate_checkpoint(self, checkpoint_id: str) -> bool:
        """Activate checkpoint in level."""
        for cp in self.level.checkpoints:
            if cp.id == checkpoint_id:
                cp.is_activated = True
                GameLogger.info(f"Activated checkpoint '{checkpoint_id}' in level '{self.level.name}'", category="LEVEL")
                return True
        return False
