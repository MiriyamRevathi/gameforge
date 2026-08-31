"""
GameForge Crafting & Upgrade Routes Module.
Serves item crafting recipes, gear upgrades, and ingredient requirements.
"""

from flask import render_template, request, redirect, url_for, Blueprint
from game.inventory.crafting_system import CraftingSystem
from game.inventory.inventory_manager import InventoryManager

crafting_bp = Blueprint("crafting", __name__, url_prefix="/crafting")


@crafting_bp.route("/")
def index():
    """Render Crafting & Upgrades view."""
    inv = InventoryManager()
    crafting = CraftingSystem(inv)
    recipes = [r.to_dict() for r in crafting.recipes.values()]
    return render_template("crafting/index.html", recipes=recipes)


@crafting_bp.route("/craft/<recipe_id>", methods=["POST"])
def craft_item(recipe_id: str):
    """Craft an item from recipe."""
    inv = InventoryManager()
    crafting = CraftingSystem(inv)
    crafting.craft_item(recipe_id)
    return redirect(url_for("crafting.index"))
