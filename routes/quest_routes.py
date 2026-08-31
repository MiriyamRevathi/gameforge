"""
GameForge Quest & Achievement Routes Module.
Serves quest board, objective trackers, and achievement badges.
"""

from flask import render_template, request, redirect, url_for
from routes import quest_bp
from services.quest_service import QuestService
from services.achievement_service import AchievementService


@quest_bp.route("/")
def index():
    """Render Quests & Achievements dashboard."""
    quest_service = QuestService()
    achievement_service = AchievementService()

    quests = quest_service.get_all_quests()
    achievements = achievement_service.get_all_achievements()

    return render_template("quests/index.html", quests=quests, achievements=achievements)
