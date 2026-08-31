"""
GameForge Inventory Service Module.
Service layer managing item catalogs, inventory equip actions, and loot generation.
"""

from typing import Any, Dict, List
from game.inventory.inventory_manager import InventoryManager
from models.item import Item, Weapon, Armor, Consumable, Collectible, ItemRarity


class InventoryService:
    """Service layer for inventory and item interactions."""

    def __init__(self) -> None:
        self.manager: InventoryManager = InventoryManager()
        self._init_demo_items()

    def _init_demo_items(self) -> None:
        """Seed initial demo items into inventory."""
        self.manager.add_item(Weapon(name="Flame Sword", damage=35, rarity=ItemRarity.RARE.value, icon="🗡️"))
        self.manager.add_item(Armor(name="Steel Plate Armor", defense=15, rarity=ItemRarity.UNCOMMON.value, icon="🛡️"))
        self.manager.add_item(Consumable(name="Greater Health Potion", heal_amount=50, icon="🧪"), quantity=5)
        self.manager.add_item(Collectible(name="Ancient Gem", score_value=250, rarity=ItemRarity.EPIC.value, icon="💎"), quantity=3)

    def get_inventory_state(self) -> Dict[str, Any]:
        """Return current inventory grid and equipment."""
        return self.manager.to_dict()

    def equip_slot(self, slot_index: int) -> bool:
        """Equip item at slot index."""
        return self.manager.equip_item(slot_index)

    def unequip_slot(self, equipment_slot: str) -> bool:
        """Unequip item from equipment slot."""
        return self.manager.unequip_item(equipment_slot)
