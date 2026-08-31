"""
GameForge Analytics Routes Module.
Serves game analytics dashboard, session telemetry summaries, and death metrics.
"""

from flask import render_template
from routes import analytics_bp
from services.analytics_service import AnalyticsService


@analytics_bp.route("/")
def index():
    """Render Analytics Dashboard."""
    data = AnalyticsService.get_analytics_dashboard_data()
    return render_template("analytics/index.html", analytics=data)
