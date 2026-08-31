"""
Unit tests for Inventory Manager and Equipment slots.
"""

from game.inventory.inventory_manager import InventoryManager
from models.item import Weapon, Armor, Consumable


def test_inventory_add_and_equip():
    """Test adding items and equipping weapons."""
    manager = InventoryManager(max_slots=10)
    sword = Weapon(name="Dragon Slayer", damage=50)

    added = manager.add_item(sword)
    assert added

    # Equip from slot 0
    equipped = manager.equip_item(0)
    assert equipped
    assert manager.equipment["Weapon"].name == "Dragon Slayer"
