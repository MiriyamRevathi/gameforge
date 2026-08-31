"""
GameForge Production Crafting Recipes Database Catalog Module.
Contains datasets for 150+ equipment, potion, scroll, and rune recipes.
"""

from typing import Any, Dict, List, Optional

CRAFTING_RECIPES: Dict[str, Dict[str, Any]] = {}

for i in range(1, 151):
    r_id = f"recipe_catalog_{i:03d}"
    
    CRAFTING_RECIPES[r_id] = {
        "id": r_id,
        "name": f"Recipe #{i:03d}: Craft Item #{i}",
        "result_item_id": f"item_catalog_preset_{i:04d}",
        "ingredients": [
            {"item_name": "Iron Ore", "required_quantity": 1 + (i % 4)},
            {"item_name": "Ancient Gem", "required_quantity": max(1, i // 20)},
        ],
        "crafting_cost_gold": 20 * i,
    }


def get_recipe_by_id(recipe_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve recipe entry by ID."""
    return CRAFTING_RECIPES.get(recipe_id)
