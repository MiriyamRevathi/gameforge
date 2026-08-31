"""
GameForge Quest Models Module.
Defines Quest, QuestReward, ObjectiveProgress, QuestType, QuestState.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel


class QuestType(str, Enum):
    """Categories of quests."""
    MAIN = "Main Quest"
    SIDE = "Side Quest"
    DAILY = "Daily Quest"
    CHALLENGE = "Challenge"


class QuestState(str, Enum):
    """Lifecycle state of a quest."""
    NOT_STARTED = "Not Started"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    FAILED = "Failed"


class QuestReward:
    """Rewards awarded upon quest completion."""

    def __init__(
        self,
        experience: int = 100,
        gold: int = 50,
        item_id: Optional[str] = None
    ) -> None:
        self.experience: int = int(experience)
        self.gold: int = int(gold)
        self.item_id: Optional[str] = item_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "experience": self.experience,
            "gold": self.gold,
            "item_id": self.item_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "QuestReward":
        if not isinstance(data, dict):
            return cls()
        return cls(
            experience=data.get("experience", 100),
            gold=data.get("gold", 50),
            item_id=data.get("item_id"),
        )


class ObjectiveProgress:
    """Individual objective tracker inside a quest."""

    def __init__(
        self,
        description: str,
        target_amount: int = 1,
        current_amount: int = 0,
        is_completed: bool = False
    ) -> None:
        self.description: str = str(description)
        self.target_amount: int = int(target_amount)
        self.current_amount: int = int(current_amount)
        self.is_completed: bool = bool(is_completed)

    def add_progress(self, amount: int = 1) -> bool:
        self.current_amount = min(self.target_amount, self.current_amount + amount)
        if self.current_amount >= self.target_amount:
            self.is_completed = True
        return self.is_completed

    def to_dict(self) -> Dict[str, Any]:
        return {
            "description": self.description,
            "target_amount": self.target_amount,
            "current_amount": self.current_amount,
            "is_completed": self.is_completed,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ObjectiveProgress":
        if not isinstance(data, dict):
            return cls(description="Defeat 5 Goblins")
        return cls(
            description=data.get("description", "Defeat 5 Goblins"),
            target_amount=data.get("target_amount", 1),
            current_amount=data.get("current_amount", 0),
            is_completed=data.get("is_completed", False),
        )


class Quest(BaseModel):
    """Main Quest model."""

    def __init__(
        self,
        title: str,
        description: str = "",
        quest_type: str = QuestType.MAIN.value,
        state: str = QuestState.NOT_STARTED.value,
        objectives: Optional[List[ObjectiveProgress]] = None,
        reward: Optional[QuestReward] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.title: str = title
        self.description: str = description
        self.quest_type: str = quest_type
        self.state: str = state
        self.objectives: List[ObjectiveProgress] = objectives if objectives is not None else []
        self.reward: QuestReward = reward if reward else QuestReward()

    def start_quest(self) -> None:
        self.state = QuestState.IN_PROGRESS.value
        self.update_timestamp()

    def update_objective(self, index: int, amount: int = 1) -> bool:
        if 0 <= index < len(self.objectives):
            self.objectives[index].add_progress(amount)
            if all(obj.is_completed for obj in self.objectives):
                self.state = QuestState.COMPLETED.value
            self.update_timestamp()
            return self.state == QuestState.COMPLETED.value
        return False

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "title": self.title,
            "description": self.description,
            "quest_type": self.quest_type,
            "state": self.state,
            "objectives": [o.to_dict() for o in self.objectives],
            "reward": self.reward.to_dict(),
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Quest":
        if not isinstance(data, dict):
            raise ValueError("Quest.from_dict requires a dictionary.")
        return cls(
            title=data.get("title", "Untitled Quest"),
            description=data.get("description", ""),
            quest_type=data.get("quest_type", QuestType.MAIN.value),
            state=data.get("state", QuestState.NOT_STARTED.value),
            objectives=[ObjectiveProgress.from_dict(o) for o in data.get("objectives", [])],
            reward=QuestReward.from_dict(data.get("reward", {})),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
