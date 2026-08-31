"""
GameForge Skill Tree Routes Module.
Serves visual Skill Tree unlocks and skill attribute configurations.
"""

from flask import render_template, request, redirect, url_for, Blueprint
from game.skills.skill_tree import SkillTreeManager

skill_bp = Blueprint("skills", __name__, url_prefix="/skills")


@skill_bp.route("/")
def index():
    """Render Skill Tree view."""
    manager = SkillTreeManager(character_class="Warrior")
    return render_template("skills/index.html", tree=manager.to_dict())


@skill_bp.route("/unlock/<skill_id>", methods=["POST"])
def unlock_skill(skill_id: str):
    """Unlock a skill node."""
    manager = SkillTreeManager(character_class="Warrior")
    manager.unlock_skill(skill_id, player_level=5)
    return redirect(url_for("skills.index"))
