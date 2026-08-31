"""
GameForge Achievement Engine Module.
Tracks achievement triggers, unlock conditions, high scores, speed runner badges, and rewards.
"""

from typing import Any, Dict, List, Optional
from models.achievement import Achievement, AchievementProgress, AchievementCategory, AchievementTrigger
from utils.logging_utils import GameLogger


class AchievementManager:
    """Manages player achievements and unlock notifications."""

    def __init__(self) -> None:
        self.achievements: Dict[str, Achievement] = {}
        self._init_default_achievements()

    def _init_default_achievements(self) -> None:
        """Seed initial game achievements."""
        a1 = Achievement(
            title="First Step to Glory",
            description="Defeat your very first enemy in combat.",
            category=AchievementCategory.COMBAT.value,
            trigger=AchievementTrigger.FIRST_VICTORY.value,
            icon="⚔️",
            progress=AchievementProgress(current=1, required=1, is_unlocked=True),
            id="ach-first-victory",
        )

        a2 = Achievement(
            title="Monster Slayer",
            description="Defeat 25 enemies across play sessions.",
            category=AchievementCategory.COMBAT.value,
            trigger=AchievementTrigger.ENEMIES_DEFEATED.value,
            icon="🐉",
            progress=AchievementProgress(current=12, required=25, is_unlocked=False),
            id="ach-monster-slayer",
        )

        a3 = Achievement(
            title="Dungeon Master",
            description="Complete Level 1: Genesis with 100% clear rate.",
            category=AchievementCategory.PROGRESSION.value,
            trigger=AchievementTrigger.LEVEL_COMPLETED.value,
            icon="🏆",
            progress=AchievementProgress(current=1, required=1, is_unlocked=True),
            id="ach-dungeon-master",
        )

        a4 = Achievement(
            title="Treasure Hunter",
            description="Collect 10 rare items or gold coins.",
            category=AchievementCategory.COLLECTION.value,
            trigger=AchievementTrigger.ITEMS_COLLECTED.value,
            icon="💰",
            progress=AchievementProgress(current=6, required=10, is_unlocked=False),
            id="ach-treasure-hunter",
        )

        self.achievements[a1.id] = a1
        self.achievements[a2.id] = a2
        self.achievements[a3.id] = a3
        self.achievements[a4.id] = a4

    def get_all_achievements(self) -> List[Achievement]:
        """Return all achievements."""
        return list(self.achievements.values())

    def update_trigger(self, trigger_name: str, value: int) -> List[Achievement]:
        """Update achievements matching trigger name and unlock if target reached."""
        unlocked = []
        for ach in self.achievements.values():
            if ach.trigger == trigger_name:
                if ach.update_progress(value):
                    unlocked.append(ach)
                    GameLogger.info(f"Unlocked Achievement '{ach.title}'!", category="ACHIEVEMENT")
        return unlocked
