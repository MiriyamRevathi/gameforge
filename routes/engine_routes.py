"""
GameForge Engine Routes Module.
Serves interactive HTML5 Canvas game views, engine controls, and settings.
"""

from flask import render_template, jsonify, request, current_app
from routes import engine_bp
from services.engine_service import EngineService
from services.project_service import ProjectService
from utils.logging_utils import GameLogger


@engine_bp.route("/play/<project_id>")
def play_game(project_id: str):
    """Render interactive HTML5 Canvas game screen."""
    GameLogger.info(f"Launching Canvas Game for project ID '{project_id}'", category="ENGINE")

    project_service = ProjectService()
    project = project_service.get_project_by_id(project_id)

    if not project:
        # Fallback to default demo project if specified ID not found
        projects = project_service.get_all_projects()
        project = projects[0] if projects else None

    return render_template(
        "engine/play.html",
        project=project,
        app_name=current_app.config.get("APP_NAME", "GameForge"),
    )


@engine_bp.route("/api/step", methods=["POST"])
def step_simulation():
    """API endpoint to step Python engine simulation forward."""
    data = request.get_json() or {}
    project_id = data.get("project_id", "proj-shadow-realm")
    delta_time = float(data.get("delta_time", 0.016))

    engine_service = EngineService()
    state = engine_service.step_simulation(project_id, delta_time)
    return jsonify(state)
