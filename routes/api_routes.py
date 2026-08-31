"""
GameForge REST API Routes Module.
Exposes RESTful endpoints for game projects, levels, health, combat resolution, and telemetry logs.
"""

from flask import jsonify, request
from routes import api_bp
from services.project_service import ProjectService
from services.level_service import LevelService
from services.combat_service import CombatService
from services.dev_service import DevService
from diagnostics.health_checker import HealthChecker
from utils.logging_utils import GameLogger


@api_bp.route("/projects", methods=["GET"])
def list_projects():
    """API endpoint to list all projects."""
    service = ProjectService()
    projects = [p.to_dict() for p in service.get_all_projects()]
    return jsonify({"projects": projects, "count": len(projects)})


@api_bp.route("/projects/<project_id>", methods=["GET"])
def get_project(project_id: str):
    """API endpoint to get single project."""
    service = ProjectService()
    project = service.get_project_by_id(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404
    return jsonify({"project": project.to_dict()})


@api_bp.route("/levels/<level_id>", methods=["GET"])
def get_level(level_id: str):
    """API endpoint to get level configuration and tilemap."""
    service = LevelService()
    level = service.get_level_by_id(level_id)
    if not level:
        return jsonify({"error": "Level not found"}), 404
    return jsonify({"level": level.to_dict()})


@api_bp.route("/health", methods=["GET"])
def api_health():
    """API health status endpoint."""
    health = HealthChecker.get_system_health()
    return jsonify(health.to_dict())


@api_bp.route("/combat/attack", methods=["POST"])
def api_combat_attack():
    """API endpoint for server-side combat damage calculation."""
    payload = request.get_json() or {}
    result = CombatService.process_attack(payload)
    return jsonify(result)


@api_bp.route("/logs", methods=["GET"])
def api_get_logs():
    """API endpoint to fetch recent developer debug logs."""
    limit = request.args.get("limit", 50, type=int)
    level = request.args.get("level", type=str)
    logs = GameLogger.get_recent_logs(limit=limit, level=level)
    return jsonify({"logs": logs, "count": len(logs)})
