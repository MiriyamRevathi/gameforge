"""
GameForge Application Entry Point.
Initializes Flask app, registers blueprints, configures error handlers, and runs server.
"""

import os
import traceback
from flask import Flask, render_template, jsonify, request
from config import Config, DevelopmentConfig
from utils.logging_utils import GameLogger


def create_app(config_class=DevelopmentConfig) -> Flask:
    """Application factory for GameForge."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure required persistence directories exist
    Config.ensure_directories()

    # Seed initial preset demo data if storage is empty
    from repositories.preset_repository import PresetRepository
    PresetRepository.seed_initial_data()

    # Register Blueprints
    from routes import (
        dashboard_bp,
        project_bp,
        engine_bp,
        level_bp,
        inventory_bp,
        quest_bp,
        analytics_bp,
        leaderboard_bp,
        dev_bp,
        admin_bp,
        api_bp,
    )

    from routes.skill_routes import skill_bp
    from routes.crafting_routes import crafting_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(project_bp)
    app.register_blueprint(engine_bp)
    app.register_blueprint(level_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(quest_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(leaderboard_bp)
    app.register_blueprint(dev_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(skill_bp)
    app.register_blueprint(crafting_bp)

    # Register Error Handlers
    @app.errorhandler(404)
    def page_not_found(error):
        GameLogger.warning(f"404 Not Found: {request.path}", category="HTTP_404")
        if request.path.startswith("/api/"):
            return jsonify({"error": "Resource not found", "path": request.path}), 404
        return render_template("errors/404.html", path=request.path), 404

    @app.errorhandler(400)
    def bad_request(error):
        GameLogger.warning(f"400 Bad Request: {request.path}", category="HTTP_400")
        if request.path.startswith("/api/"):
            return jsonify({"error": "Bad Request", "details": str(error)}), 400
        return render_template("errors/404.html", message="Bad Request"), 400

    @app.errorhandler(403)
    def forbidden(error):
        GameLogger.warning(f"403 Forbidden: {request.path}", category="HTTP_403")
        if request.path.startswith("/api/"):
            return jsonify({"error": "Access Forbidden"}), 403
        return render_template("errors/404.html", message="Forbidden Access"), 403

    @app.errorhandler(500)
    def internal_server_error(error):
        err_msg = str(error)
        tb = traceback.format_exc()
        GameLogger.error(f"500 Internal Error on {request.path}: {err_msg}\n{tb}", category="HTTP_500")
        if request.path.startswith("/api/"):
            return jsonify({"error": "Internal Server Error", "message": err_msg}), 500
        return render_template("errors/500.html", error_message=err_msg), 500

    @app.errorhandler(Exception)
    def handle_unexpected_exception(error):
        err_msg = str(error)
        tb = traceback.format_exc()
        GameLogger.error(f"Unhandled Exception on {request.path}: {err_msg}\n{tb}", category="UNHANDLED_EXCEPTION")
        if request.path.startswith("/api/"):
            return jsonify({"error": "Unexpected Error", "message": err_msg}), 500
        return render_template("errors/500.html", error_message=err_msg), 500

    GameLogger.info("GameForge Flask application initialized successfully.", category="STARTUP")
    return app


app = create_app()

if __name__ == "__main__":
    print("=" * 60)
    print("  GameForge Engine Server Running!")
    print("  Open in browser: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
