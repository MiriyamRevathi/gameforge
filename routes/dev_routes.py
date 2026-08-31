"""
GameForge Developer Dashboard Routes Module.
Serves live FPS monitor, entity inspector, debug event log stream, and performance metrics.
"""

from flask import render_template
from routes import dev_bp
from services.dev_service import DevService


@dev_bp.route("/")
def index():
    """Render Developer & Debug Dashboard."""
    service = DevService()
    metrics = service.get_live_metrics()
    return render_template("developer/index.html", metrics=metrics)
