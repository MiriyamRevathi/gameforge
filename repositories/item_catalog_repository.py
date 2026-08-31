"""
GameForge Item Catalog Repository Module.
Preset catalog of equippable weapons, armor pieces, potions, and collectibles.
"""

from typing import List
from models.item import Item, Weapon, Armor, Consumable, Collectible, ItemRarity, EquipmentSlot


class ItemCatalogRepository:
    """Catalog repository providing preset item templates."""

    @staticmethod
    def get_preset_weapons() -> List[Weapon]:
        """Return preset weapons catalog."""
        return [
            Weapon(name="Iron Sword", damage=15, attack_speed=1.0, icon="🗡️"),
            Weapon(name="Steel Longsword", damage=25, attack_speed=1.1, rarity=ItemRarity.UNCOMMON.value, icon="⚔️"),
            Weapon(name="Flame Blade", damage=45, attack_speed=1.2, crit_bonus=10.0, rarity=ItemRarity.RARE.value, icon="🔥"),
            Weapon(name="Thunder Strike Spear", damage=60, attack_speed=1.4, crit_bonus=15.0, rarity=ItemRarity.EPIC.value, icon="⚡"),
            Weapon(name="Void Destroyer Greatsword", damage=95, attack_speed=0.9, crit_bonus=25.0, rarity=ItemRarity.LEGENDARY.value, icon="🗡️"),
        ]

    @staticmethod
    def get_preset_armors() -> List[Armor]:
        """Return preset armors catalog."""
        return [
            Armor(name="Cloth Vest", defense=5, health_bonus=10, equipment_slot=EquipmentSlot.CHEST.value, icon="👕"),
            Armor(name="Leather Cuirass", defense=12, health_bonus=25, equipment_slot=EquipmentSlot.CHEST.value, rarity=ItemRarity.UNCOMMON.value, icon="🛡️"),
            Armor(name="Iron Plate Mail", defense=25, health_bonus=50, equipment_slot=EquipmentSlot.CHEST.value, rarity=ItemRarity.RARE.value, icon="🛡️"),
            Armor(name="Dragon Scale Armor", defense=50, health_bonus=120, equipment_slot=EquipmentSlot.CHEST.value, rarity=ItemRarity.LEGENDARY.value, icon="🛡️"),
        ]

    @staticmethod
    def get_preset_consumables() -> List[Consumable]:
        """Return preset consumables catalog."""
        return [
            Consumable(name="Small Health Potion", heal_amount=25, icon="🧪"),
            Consumable(name="Greater Health Potion", heal_amount=60, rarity=ItemRarity.UNCOMMON.value, icon="🧪"),
            Consumable(name="Stamina Elixir", heal_amount=0, stamina_amount=50.0, icon="🍷"),
        ]
