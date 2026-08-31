"""
GameForge Quest Service Module.
Service layer managing quest progression, active quest tracking, and objective payouts.
"""

from typing import Any, Dict, List, Optional
from game.quests.quest_manager import QuestManager
from models.quest import Quest


class QuestService:
    """Service layer for quest management."""

    def __init__(self) -> None:
        self.manager: QuestManager = QuestManager()

    def get_all_quests(self) -> List[Quest]:
        """Return list of all quests."""
        return self.manager.get_all_quests()

    def update_objective(self, quest_id: str, objective_index: int, amount: int = 1) -> Optional[Quest]:
        """Update quest objective."""
        return self.manager.update_objective_progress(quest_id, objective_index, amount)
