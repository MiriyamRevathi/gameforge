"""
GameForge Leaderboard Routes Module.
Serves local leaderboard rankings, score submissions, and filters.
"""

from flask import render_template, request, redirect, url_for
from routes import leaderboard_bp
from services.leaderboard_service import LeaderboardService


@leaderboard_bp.route("/")
def index():
    """Render Leaderboard page."""
    service = LeaderboardService()
    scores = service.get_top_leaderboard(limit=25)
    return render_template("leaderboard/index.html", scores=scores)


@leaderboard_bp.route("/submit", methods=["POST"])
def submit_score():
    """Submit new score to leaderboard."""
    service = LeaderboardService()
    player_name = request.form.get("player_name", "Hero")
    score = int(request.form.get("score", 0))
    level_name = request.form.get("level_name", "Level 1: Genesis")
    service.submit_score(player_name, score, level_name)
    return redirect(url_for("leaderboard.index"))
