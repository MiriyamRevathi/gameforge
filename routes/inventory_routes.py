"""
GameForge Inventory & Item Catalog Routes Module.
Serves inventory view, item equip/unequip controls, and item catalog.
"""

from flask import render_template, request, redirect, url_for, jsonify
from routes import inventory_bp
from services.inventory_service import InventoryService


@inventory_bp.route("/")
def index():
    """Render Inventory & Equipment Management page."""
    service = InventoryService()
    state = service.get_inventory_state()
    return render_template("inventory/index.html", inventory=state)


@inventory_bp.route("/equip/<int:slot_index>", methods=["POST"])
def equip_slot(slot_index: int):
    """Equip item from inventory slot."""
    service = InventoryService()
    service.equip_slot(slot_index)
    return redirect(url_for("inventory.index"))


@inventory_bp.route("/unequip/<equipment_slot>", methods=["POST"])
def unequip_slot(equipment_slot: str):
    """Unequip item from equipment slot."""
    service = InventoryService()
    service.unequip_slot(equipment_slot)
    return redirect(url_for("inventory.index"))
