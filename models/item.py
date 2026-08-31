"""
GameForge Item & Inventory Models Module.
Defines Item, Weapon, Armor, Consumable, Collectible, InventorySlot, Enums.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel


class ItemType(str, Enum):
    """Categories of inventory items."""
    WEAPON = "Weapon"
    ARMOR = "Armor"
    CONSUMABLE = "Consumable"
    COLLECTIBLE = "Collectible"
    QUEST_ITEM = "Quest Item"


class ItemRarity(str, Enum):
    """Rarity tiers for items."""
    COMMON = "Common"
    UNCOMMON = "Uncommon"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"


class EquipmentSlot(str, Enum):
    """Equippable slots on player character."""
    WEAPON = "Weapon"
    CHEST = "Chest"
    HELMET = "Helmet"
    SHIELD = "Shield"
    RING = "Ring"
    NONE = "None"


class Item(BaseModel):
    """Base Item model."""

    def __init__(
        self,
        name: str,
        description: str = "",
        item_type: str = ItemType.COLLECTIBLE.value,
        rarity: str = ItemRarity.COMMON.value,
        value: int = 10,
        stackable: bool = True,
        max_stack: int = 99,
        icon: str = "📦",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.description: str = description
        self.item_type: str = item_type
        self.rarity: str = rarity
        self.value: int = int(value)
        self.stackable: bool = bool(stackable)
        self.max_stack: int = int(max_stack)
        self.icon: str = icon

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "description": self.description,
            "item_type": self.item_type,
            "rarity": self.rarity,
            "value": self.value,
            "stackable": self.stackable,
            "max_stack": self.max_stack,
            "icon": self.icon,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        if not isinstance(data, dict):
            raise ValueError("Item.from_dict requires a dictionary.")
        item_type = data.get("item_type", ItemType.COLLECTIBLE.value)
        if item_type == ItemType.WEAPON.value:
            return Weapon.from_dict(data)
        if item_type == ItemType.ARMOR.value:
            return Armor.from_dict(data)
        if item_type == ItemType.CONSUMABLE.value:
            return Consumable.from_dict(data)
        if item_type == ItemType.COLLECTIBLE.value:
            return Collectible.from_dict(data)

        return cls(
            name=data.get("name", "Unknown Item"),
            description=data.get("description", ""),
            item_type=item_type,
            rarity=data.get("rarity", ItemRarity.COMMON.value),
            value=data.get("value", 10),
            stackable=data.get("stackable", True),
            max_stack=data.get("max_stack", 99),
            icon=data.get("icon", "📦"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class Weapon(Item):
    """Equippable weapon item."""

    def __init__(
        self,
        name: str,
        damage: int = 15,
        attack_speed: float = 1.0,
        crit_bonus: float = 5.0,
        equipment_slot: str = EquipmentSlot.WEAPON.value,
        description: str = "",
        rarity: str = ItemRarity.COMMON.value,
        value: int = 50,
        icon: str = "⚔️",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            item_type=ItemType.WEAPON.value,
            rarity=rarity,
            value=value,
            stackable=False,
            max_stack=1,
            icon=icon,
            id=id,
            created_at=created_at,
            updated_at=updated_at,
        )
        self.damage: int = int(damage)
        self.attack_speed: float = float(attack_speed)
        self.crit_bonus: float = float(crit_bonus)
        self.equipment_slot: str = equipment_slot

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "damage": self.damage,
            "attack_speed": self.attack_speed,
            "crit_bonus": self.crit_bonus,
            "equipment_slot": self.equipment_slot,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Weapon":
        if not isinstance(data, dict):
            raise ValueError("Weapon.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Basic Sword"),
            damage=data.get("damage", 15),
            attack_speed=data.get("attack_speed", 1.0),
            crit_bonus=data.get("crit_bonus", 5.0),
            equipment_slot=data.get("equipment_slot", EquipmentSlot.WEAPON.value),
            description=data.get("description", ""),
            rarity=data.get("rarity", ItemRarity.COMMON.value),
            value=data.get("value", 50),
            icon=data.get("icon", "⚔️"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class Armor(Item):
    """Equippable armor piece."""

    def __init__(
        self,
        name: str,
        defense: int = 10,
        health_bonus: int = 20,
        equipment_slot: str = EquipmentSlot.CHEST.value,
        description: str = "",
        rarity: str = ItemRarity.COMMON.value,
        value: int = 50,
        icon: str = "🛡️",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            item_type=ItemType.ARMOR.value,
            rarity=rarity,
            value=value,
            stackable=False,
            max_stack=1,
            icon=icon,
            id=id,
            created_at=created_at,
            updated_at=updated_at,
        )
        self.defense: int = int(defense)
        self.health_bonus: int = int(health_bonus)
        self.equipment_slot: str = equipment_slot

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "defense": self.defense,
            "health_bonus": self.health_bonus,
            "equipment_slot": self.equipment_slot,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Armor":
        if not isinstance(data, dict):
            raise ValueError("Armor.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Iron Vest"),
            defense=data.get("defense", 10),
            health_bonus=data.get("health_bonus", 20),
            equipment_slot=data.get("equipment_slot", EquipmentSlot.CHEST.value),
            description=data.get("description", ""),
            rarity=data.get("rarity", ItemRarity.COMMON.value),
            value=data.get("value", 50),
            icon=data.get("icon", "🛡️"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class Consumable(Item):
    """Usable item like health potion or stamina elixir."""

    def __init__(
        self,
        name: str,
        heal_amount: int = 30,
        stamina_amount: float = 30.0,
        description: str = "",
        rarity: str = ItemRarity.COMMON.value,
        value: int = 15,
        icon: str = "🧪",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            item_type=ItemType.CONSUMABLE.value,
            rarity=rarity,
            value=value,
            stackable=True,
            max_stack=20,
            icon=icon,
            id=id,
            created_at=created_at,
            updated_at=updated_at,
        )
        self.heal_amount: int = int(heal_amount)
        self.stamina_amount: float = float(stamina_amount)

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "heal_amount": self.heal_amount,
            "stamina_amount": self.stamina_amount,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Consumable":
        if not isinstance(data, dict):
            raise ValueError("Consumable.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Health Potion"),
            heal_amount=data.get("heal_amount", 30),
            stamina_amount=data.get("stamina_amount", 30.0),
            description=data.get("description", ""),
            rarity=data.get("rarity", ItemRarity.COMMON.value),
            value=data.get("value", 15),
            icon=data.get("icon", "🧪"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class Collectible(Item):
    """Collectible coin, gem, or key item."""

    def __init__(
        self,
        name: str,
        score_value: int = 50,
        description: str = "",
        rarity: str = ItemRarity.COMMON.value,
        value: int = 5,
        icon: str = "🪙",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(
            name=name,
            description=description,
            item_type=ItemType.COLLECTIBLE.value,
            rarity=rarity,
            value=value,
            stackable=True,
            max_stack=999,
            icon=icon,
            id=id,
            created_at=created_at,
            updated_at=updated_at,
        )
        self.score_value: int = int(score_value)

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "score_value": self.score_value,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Collectible":
        if not isinstance(data, dict):
            raise ValueError("Collectible.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Gold Coin"),
            score_value=data.get("score_value", 50),
            description=data.get("description", ""),
            rarity=data.get("rarity", ItemRarity.COMMON.value),
            value=data.get("value", 5),
            icon=data.get("icon", "🪙"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class InventorySlot:
    """Represents a slot inside inventory holding an item reference and quantity."""

    def __init__(
        self,
        slot_index: int,
        item: Optional[Item] = None,
        quantity: int = 0
    ) -> None:
        self.slot_index: int = int(slot_index)
        self.item: Optional[Item] = item
        self.quantity: int = int(quantity)

    def is_empty(self) -> bool:
        return self.item is None or self.quantity <= 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "slot_index": self.slot_index,
            "item": self.item.to_dict() if self.item else None,
            "quantity": self.quantity,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "InventorySlot":
        if not isinstance(data, dict):
            return cls(slot_index=0)
        item_data = data.get("item")
        item_obj = Item.from_dict(item_data) if isinstance(item_data, dict) else None
        return cls(
            slot_index=data.get("slot_index", 0),
            item=item_obj,
            quantity=data.get("quantity", 0),
        )
