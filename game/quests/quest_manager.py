"""
GameForge Quest Manager Module.
Handles quest progression, objective triggers, status transitions, and reward distribution.
"""

from typing import Any, Dict, List, Optional
from models.quest import Quest, QuestReward, ObjectiveProgress, QuestType, QuestState
from utils.logging_utils import GameLogger


class QuestManager:
    """Manages active and completed quests."""

    def __init__(self) -> None:
        self.quests: Dict[str, Quest] = {}
        self._init_default_quests()

    def _init_default_quests(self) -> None:
        """Seed initial main and side quests."""
        q1 = Quest(
            title="Genesis Trial",
            description="Clear Level 1 and defeat the Goblin Scout to prove your combat worth.",
            quest_type=QuestType.MAIN.value,
            state=QuestState.IN_PROGRESS.value,
            objectives=[
                ObjectiveProgress("Defeat 2 Goblin Scouts", target_amount=2),
                ObjectiveProgress("Reach Level Exit Portal", target_amount=1),
            ],
            reward=QuestReward(experience=250, gold=100),
            id="quest-genesis-trial",
        )

        q2 = Quest(
            title="Loot Collector",
            description="Collect 5 ancient coins scattered across the levels.",
            quest_type=QuestType.SIDE.value,
            state=QuestState.IN_PROGRESS.value,
            objectives=[
                ObjectiveProgress("Collect Gold Coins", target_amount=5),
            ],
            reward=QuestReward(experience=150, gold=50),
            id="quest-loot-collector",
        )

        self.quests[q1.id] = q1
        self.quests[q2.id] = q2

    def get_all_quests(self) -> List[Quest]:
        """Return list of all registered quests."""
        return list(self.quests.values())

    def update_objective_progress(self, quest_id: str, objective_index: int, amount: int = 1) -> Optional[Quest]:
        """Update objective progress count for a quest."""
        if quest_id in self.quests:
            quest = self.quests[quest_id]
            is_completed = quest.update_objective(objective_index, amount)
            if is_completed:
                GameLogger.info(f"Completed Quest '{quest.title}'!", category="QUEST")
            return quest
        return None
