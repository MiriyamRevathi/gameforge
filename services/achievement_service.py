"""
GameForge Achievement Service Module.
Service layer managing achievement unlocks, badges, and progress tracking.
"""

from typing import Any, Dict, List
from game.achievements.achievement_manager import AchievementManager
from models.achievement import Achievement


class AchievementService:
    """Service layer for achievement tracking."""

    def __init__(self) -> None:
        self.manager: AchievementManager = AchievementManager()

    def get_all_achievements(self) -> List[Achievement]:
        """Return all achievements."""
        return self.manager.get_all_achievements()

    def trigger_event(self, trigger_name: str, value: int) -> List[Achievement]:
        """Trigger event and return newly unlocked achievements."""
        return self.manager.update_trigger(trigger_name, value)
