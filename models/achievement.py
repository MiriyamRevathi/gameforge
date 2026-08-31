"""
GameForge Achievement Models Module.
Defines Achievement, AchievementProgress, AchievementCategory, AchievementTrigger.
"""

from enum import Enum
from typing import Any, Dict, Optional
from models.base_model import BaseModel


class AchievementCategory(str, Enum):
    """Achievement grouping."""
    COMBAT = "Combat"
    PROGRESSION = "Progression"
    COLLECTION = "Collection"
    SPEEDRUN = "Speed Run"
    MASTERY = "Mastery"


class AchievementTrigger(str, Enum):
    """Trigger conditions for achievements."""
    FIRST_VICTORY = "first_victory"
    ENEMIES_DEFEATED = "enemies_defeated"
    BOSS_DEFEATED = "boss_defeated"
    LEVEL_COMPLETED = "level_completed"
    HIGH_SCORE = "high_score"
    ITEMS_COLLECTED = "items_collected"


class AchievementProgress:
    """Tracking progress for an achievement."""

    def __init__(self, current: int = 0, required: int = 1, is_unlocked: bool = False) -> None:
        self.current: int = int(current)
        self.required: int = int(required)
        self.is_unlocked: bool = bool(is_unlocked)

    def percentage(self) -> float:
        if self.required <= 0:
            return 100.0
        return min(100.0, (self.current / self.required) * 100.0)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "current": self.current,
            "required": self.required,
            "is_unlocked": self.is_unlocked,
            "percentage": self.percentage(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AchievementProgress":
        if not isinstance(data, dict):
            return cls()
        return cls(
            current=data.get("current", 0),
            required=data.get("required", 1),
            is_unlocked=data.get("is_unlocked", False),
        )


class Achievement(BaseModel):
    """Main Achievement model."""

    def __init__(
        self,
        title: str,
        description: str = "",
        category: str = AchievementCategory.COMBAT.value,
        trigger: str = AchievementTrigger.FIRST_VICTORY.value,
        icon: str = "🏆",
        progress: Optional[AchievementProgress] = None,
        reward_score: int = 500,
        unlocked_at: Optional[str] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.title: str = title
        self.description: str = description
        self.category: str = category
        self.trigger: str = trigger
        self.icon: str = icon
        self.progress: AchievementProgress = progress if progress else AchievementProgress()
        self.reward_score: int = int(reward_score)
        self.unlocked_at: Optional[str] = unlocked_at

    def update_progress(self, current_value: int) -> bool:
        """Update current progress and trigger unlock if target reached."""
        self.progress.current = current_value
        if self.progress.current >= self.progress.required and not self.progress.is_unlocked:
            self.progress.is_unlocked = True
            from datetime import datetime
            self.unlocked_at = datetime.utcnow().isoformat()
            self.update_timestamp()
            return True
        return False

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "trigger": self.trigger,
            "icon": self.icon,
            "progress": self.progress.to_dict(),
            "reward_score": self.reward_score,
            "unlocked_at": self.unlocked_at,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Achievement":
        if not isinstance(data, dict):
            raise ValueError("Achievement.from_dict requires a dictionary.")
        return cls(
            title=data.get("title", "First Step"),
            description=data.get("description", ""),
            category=data.get("category", AchievementCategory.COMBAT.value),
            trigger=data.get("trigger", AchievementTrigger.FIRST_VICTORY.value),
            icon=data.get("icon", "🏆"),
            progress=AchievementProgress.from_dict(data.get("progress", {})),
            reward_score=data.get("reward_score", 500),
            unlocked_at=data.get("unlocked_at"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
