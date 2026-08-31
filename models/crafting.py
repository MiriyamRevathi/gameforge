"""
GameForge Item Crafting & Upgrade Models Module.
Defines CraftingRecipe, RecipeIngredient, ItemUpgradeTier.
"""

from typing import Any, Dict, List, Optional
from models.item import Item


class RecipeIngredient:
    """Ingredient requirement for crafting recipe."""

    def __init__(self, item_name: str, required_quantity: int = 1) -> None:
        self.item_name: str = str(item_name)
        self.required_quantity: int = int(required_quantity)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "item_name": self.item_name,
            "required_quantity": self.required_quantity,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "RecipeIngredient":
        if not isinstance(data, dict):
            return cls("Iron Ore", 1)
        return cls(
            item_name=data.get("item_name", "Iron Ore"),
            required_quantity=data.get("required_quantity", 1),
        )


class CraftingRecipe:
    """Crafting recipe definition."""

    def __init__(
        self,
        id: str,
        name: str,
        result_item: Optional[Item] = None,
        ingredients: Optional[List[RecipeIngredient]] = None,
        crafting_cost_gold: int = 25
    ) -> None:
        self.id: str = str(id)
        self.name: str = str(name)
        self.result_item: Optional[Item] = result_item
        self.ingredients: List[RecipeIngredient] = ingredients if ingredients is not None else []
        self.crafting_cost_gold: int = int(crafting_cost_gold)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "result_item": self.result_item.to_dict() if self.result_item else None,
            "ingredients": [i.to_dict() for i in self.ingredients],
            "crafting_cost_gold": self.crafting_cost_gold,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CraftingRecipe":
        if not isinstance(data, dict):
            return cls(id="recipe-1", name="Basic Recipe")
        result_data = data.get("result_item")
        result_obj = Item.from_dict(result_data) if isinstance(result_data, dict) else None
        return cls(
            id=data.get("id", "recipe-1"),
            name=data.get("name", "Basic Recipe"),
            result_item=result_obj,
            ingredients=[RecipeIngredient.from_dict(i) for i in data.get("ingredients", [])],
            crafting_cost_gold=data.get("crafting_cost_gold", 25),
        )
