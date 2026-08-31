"""
GameForge Analytics Service Module.
Service layer for fetching telemetry summaries and metrics reports.
"""

from typing import Any, Dict
from analytics.report_generator import ReportGenerator


class AnalyticsService:
    """Service layer for analytics metrics."""

    @staticmethod
    def get_analytics_dashboard_data() -> Dict[str, Any]:
        """Return analytics summary dictionary for UI rendering."""
        return ReportGenerator.generate_full_report()
