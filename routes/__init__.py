"""
GameForge Routes Package.
Contains blueprint definitions for dashboard, projects, engine, analytics, admin, etc.
"""

from flask import Blueprint

dashboard_bp = Blueprint("dashboard", __name__)
project_bp = Blueprint("projects", __name__, url_prefix="/projects")
engine_bp = Blueprint("engine", __name__, url_prefix="/engine")
level_bp = Blueprint("levels", __name__, url_prefix="/levels")
inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")
quest_bp = Blueprint("quests", __name__, url_prefix="/quests")
analytics_bp = Blueprint("analytics", __name__, url_prefix="/analytics")
leaderboard_bp = Blueprint("leaderboard", __name__, url_prefix="/leaderboard")
dev_bp = Blueprint("dev", __name__, url_prefix="/developer")
admin_bp = Blueprint("admin", __name__, url_prefix="/admin")
api_bp = Blueprint("api", __name__, url_prefix="/api/v1")

# Import route handlers to attach view functions to blueprints
import routes.dashboard_routes
import routes.project_routes
import routes.engine_routes
import routes.level_routes
import routes.inventory_routes
import routes.quest_routes
import routes.analytics_routes
import routes.leaderboard_routes
import routes.dev_routes
import routes.admin_routes
import routes.api_routes

__all__ = [
    "dashboard_bp",
    "project_bp",
    "engine_bp",
    "level_bp",
    "inventory_bp",
    "quest_bp",
    "analytics_bp",
    "leaderboard_bp",
    "dev_bp",
    "admin_bp",
    "api_bp",
]
