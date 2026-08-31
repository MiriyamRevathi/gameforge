"""
Unit tests for Quest System and Achievement triggers.
"""

from game.quests.quest_manager import QuestManager
from game.achievements.achievement_manager import AchievementManager


def test_quest_progress():
    """Test quest objective updates."""
    manager = QuestManager()
    quests = manager.get_all_quests()
    assert len(quests) > 0

    q_id = quests[0].id
    quest = manager.update_objective_progress(q_id, 0, amount=1)
    assert quest is not None


def test_achievement_triggers():
    """Test achievement unlock triggers."""
    manager = AchievementManager()
    unlocked = manager.update_trigger("enemies_defeated", 25)
    assert len(unlocked) > 0
    assert unlocked[0].progress.is_unlocked
