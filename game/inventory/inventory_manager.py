"""
GameForge Inventory System Manager Module.
Handles 30-slot inventory grid management, item stacking, equipping, unequipping, and loot tables.
"""

from typing import Any, Dict, List, Optional
from models.item import Item, Weapon, Armor, Consumable, Collectible, InventorySlot, EquipmentSlot
from utils.logging_utils import GameLogger


class InventoryManager:
    """Manages player inventory slots and equipment."""

    def __init__(self, max_slots: int = 30) -> None:
        self.max_slots: int = int(max_slots)
        self.slots: List[InventorySlot] = [InventorySlot(slot_index=i) for i in range(self.max_slots)]
        self.equipment: Dict[str, Optional[Item]] = {
            EquipmentSlot.WEAPON.value: Weapon(name="Starter Sword", damage=10),
            EquipmentSlot.CHEST.value: Armor(name="Cloth Vest", defense=2),
            EquipmentSlot.HELMET.value: None,
            EquipmentSlot.SHIELD.value: None,
            EquipmentSlot.RING.value: None,
        }

    def add_item(self, item: Item, quantity: int = 1) -> bool:
        """Add item to inventory with stacking if applicable."""
        # 1. Try stacking in existing slot if item is stackable
        if item.stackable:
            for slot in self.slots:
                if not slot.is_empty() and slot.item and slot.item.name == item.name:
                    if slot.quantity < item.max_stack:
                        addable = min(quantity, item.max_stack - slot.quantity)
                        slot.quantity += addable
                        quantity -= addable
                        if quantity <= 0:
                            return True

        # 2. Find empty slot for remaining quantity
        for slot in self.slots:
            if slot.is_empty():
                slot.item = item
                slot.quantity = min(quantity, item.max_stack)
                GameLogger.info(f"Added item '{item.name}' (x{slot.quantity}) to inventory slot {slot.slot_index}", category="INVENTORY")
                return True

        GameLogger.warning("Inventory is full! Cannot add item.", category="INVENTORY")
        return False

    def remove_item(self, slot_index: int, quantity: int = 1) -> bool:
        """Remove item quantity from inventory slot."""
        if 0 <= slot_index < len(self.slots):
            slot = self.slots[slot_index]
            if not slot.is_empty():
                slot.quantity -= quantity
                if slot.quantity <= 0:
                    slot.item = None
                    slot.quantity = 0
                return True
        return False

    def equip_item(self, slot_index: int) -> bool:
        """Equip weapon or armor from inventory slot."""
        if 0 <= slot_index < len(self.slots):
            slot = self.slots[slot_index]
            if not slot.is_empty() and slot.item:
                item = slot.item
                slot_type = getattr(item, "equipment_slot", None)
                if slot_type and slot_type in self.equipment:
                    # Swap currently equipped item into inventory slot
                    old_equipped = self.equipment[slot_type]
                    self.equipment[slot_type] = item
                    slot.item = old_equipped
                    if not old_equipped:
                        slot.quantity = 0
                    GameLogger.info(f"Equipped '{item.name}' into slot {slot_type}", category="INVENTORY")
                    return True
        return False

    def unequip_item(self, equipment_slot: str) -> bool:
        """Unequip item from equipment slot back to inventory."""
        if equipment_slot in self.equipment and self.equipment[equipment_slot]:
            item = self.equipment[equipment_slot]
            if item and self.add_item(item, quantity=1):
                self.equipment[equipment_slot] = None
                return True
        return False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "max_slots": self.max_slots,
            "slots": [s.to_dict() for s in self.slots],
            "equipment": {k: v.to_dict() if v else None for k, v in self.equipment.items()},
        }
