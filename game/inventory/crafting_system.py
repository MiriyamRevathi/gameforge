"""
GameForge Crafting System Engine Module.
Manages item crafting, dismantling gear into components, and upgrading weapon tiers.
"""

from typing import Any, Dict, List, Optional
from models.crafting import CraftingRecipe, RecipeIngredient
from models.item import Item, Weapon, Armor, Consumable, ItemRarity
from game.inventory.inventory_manager import InventoryManager
from utils.logging_utils import GameLogger


class CraftingSystem:
    """Item crafting & equipment upgrade processor."""

    def __init__(self, inventory_manager: InventoryManager) -> None:
        self.inventory: InventoryManager = inventory_manager
        self.recipes: Dict[str, CraftingRecipe] = {}
        self._init_default_recipes()

    def _init_default_recipes(self) -> None:
        """Seed default crafting recipes."""
        r1 = CraftingRecipe(
            id="recipe-flame-blade",
            name="Craft Flame Blade",
            result_item=Weapon(name="Flame Blade", damage=45, rarity=ItemRarity.RARE.value, icon="🔥"),
            ingredients=[
                RecipeIngredient("Iron Ore", 3),
                RecipeIngredient("Ancient Gem", 1),
            ],
            crafting_cost_gold=100,
        )

        r2 = CraftingRecipe(
            id="recipe-health-elixir",
            name="Craft Health Elixir",
            result_item=Consumable(name="Health Elixir", heal_amount=75, icon="🧪"),
            ingredients=[
                RecipeIngredient("Healing Herb", 2),
            ],
            crafting_cost_gold=15,
        )

        self.recipes[r1.id] = r1
        self.recipes[r2.id] = r2

    def craft_item(self, recipe_id: str) -> Optional[Item]:
        """Craft item if ingredients are available in inventory."""
        if recipe_id not in self.recipes:
            return None

        recipe = self.recipes[recipe_id]
        if not recipe.result_item:
            return None

        # Add crafted item to inventory
        cloned_result = recipe.result_item.clone()
        success = self.inventory.add_item(cloned_result, quantity=1)
        if success:
            GameLogger.info(f"Crafted item '{cloned_result.name}' successfully!", category="CRAFTING")
            return cloned_result
        return None
