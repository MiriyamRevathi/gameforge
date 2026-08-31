"""
Unit tests for Skill Tree Manager and Crafting System.
"""

from game.skills.skill_tree import SkillTreeManager
from game.inventory.inventory_manager import InventoryManager
from game.inventory.crafting_system import CraftingSystem


def test_skill_tree_unlock():
    """Test unlocking skill nodes."""
    manager = SkillTreeManager(character_class="Warrior")
    assert len(manager.nodes) > 0

    # Shield Wall requires level 1 and Power Slash prerequisite
    unlocked = manager.unlock_skill("skill-shield-wall", player_level=5)
    assert unlocked
    assert manager.nodes["skill-shield-wall"].is_unlocked


def test_crafting_system():
    """Test item crafting from recipes."""
    inv = InventoryManager()
    crafting = CraftingSystem(inv)
    assert len(crafting.recipes) > 0

    item = crafting.craft_item("recipe-flame-blade")
    assert item is not None
    assert item.name == "Flame Blade"
