"""
GameForge Level Management Routes Module.
Serves level management screens, visual tilemap editor, and spawn points.
"""

from flask import render_template, request, redirect, url_for, jsonify
from routes import level_bp
from services.level_service import LevelService


@level_bp.route("/")
def index():
    """Render levels overview and visual tilemap painter."""
    service = LevelService()
    levels = service.get_all_levels()
    selected_level = levels[0] if levels else None
    return render_template("levels/index.html", levels=levels, selected_level=selected_level)


@level_bp.route("/<level_id>")
def view_level(level_id: str):
    """View specific level in tile painter."""
    service = LevelService()
    levels = service.get_all_levels()
    selected_level = service.get_level_by_id(level_id)
    return render_template("levels/index.html", levels=levels, selected_level=selected_level)


@level_bp.route("/new", methods=["POST"])
def create_level():
    """Create a new custom level."""
    service = LevelService()
    name = request.form.get("name", "New Level")
    level = service.create_custom_level(name)
    return redirect(url_for("levels.view_level", level_id=level.id))
