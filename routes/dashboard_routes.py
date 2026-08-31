"""
GameForge Dashboard Routes Module.
Renders main overview, activity, game stats, and quick links.
"""

from flask import render_template, current_app, jsonify
from routes import dashboard_bp
from utils.logging_utils import GameLogger


@dashboard_bp.route("/")
def index():
    """Render main dashboard with summary statistics, games, and activity."""
    GameLogger.info("Navigated to main dashboard page.", category="NAVIGATION")
    
    # Overview statistics mock/initial state (will connect to services in feature branch 2+)
    stats = {
        "total_games": 4,
        "published_games": 2,
        "active_projects": 3,
        "total_play_sessions": 142,
        "total_players": 89,
        "avg_session_length": "14m 20s",
        "system_health": "100% Operational",
        "fps_target": 60,
    }
    
    recent_projects = [
        {
            "id": "proj-shadow-realm",
            "name": "Shadow Realm ARPG",
            "genre": "Action RPG",
            "difficulty": "Hard",
            "fps": 60,
            "created_at": "2026-08-28",
            "status": "Active",
            "progress": 85,
        },
        {
            "id": "proj-cyber-runner",
            "name": "Cyber Runner 2099",
            "genre": "Platformer",
            "difficulty": "Medium",
            "fps": 60,
            "created_at": "2026-08-29",
            "status": "Active",
            "progress": 60,
        },
        {
            "id": "proj-dungeon-quest",
            "name": "Dungeon Quest Engine",
            "genre": "Dungeon Crawler",
            "difficulty": "Easy",
            "fps": 60,
            "created_at": "2026-08-30",
            "status": "Published",
            "progress": 100,
        },
    ]

    recent_activity = [
        {"time": "10 mins ago", "event": "Project 'Shadow Realm ARPG' configuration updated"},
        {"time": "42 mins ago", "event": "New high score recorded: 48,200 pts by PlayerX"},
        {"time": "2 hours ago", "event": "Level 3 map saved with 42 collision tiles"},
        {"time": "5 hours ago", "event": "Achievement 'Boss Slayer' unlocked"},
    ]

    return render_template(
        "dashboard.html",
        stats=stats,
        recent_projects=recent_projects,
        recent_activity=recent_activity,
        app_name=current_app.config.get("APP_NAME", "GameForge"),
    )


@dashboard_bp.route("/health")
def health_check():
    """Return JSON system health status for diagnostics."""
    return jsonify({
        "status": "healthy",
        "app": current_app.config.get("APP_NAME"),
        "version": current_app.config.get("APP_VERSION"),
        "telemetry": current_app.config.get("ENABLE_TELEMETRY"),
    })
