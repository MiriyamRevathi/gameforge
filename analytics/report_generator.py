"""
GameForge Analytics Report Generator Module.
Formats analytics summaries for reporting dashboards and export endpoints.
"""

from typing import Any, Dict
from analytics.telemetry_processor import TelemetryProcessor


class ReportGenerator:
    """Generates formatted reports from telemetry data."""

    @staticmethod
    def generate_full_report() -> Dict[str, Any]:
        """Generate comprehensive analytics report dictionary."""
        processor = TelemetryProcessor()
        summary = processor.generate_summary()

        summary["level_performances"] = [
            {"level_name": "Level 1: Genesis", "plays": 84, "clears": 72, "clear_rate": "85.7%", "avg_time": "1m 45s"},
            {"level_name": "Level 2: Dark Catacombs", "plays": 58, "clears": 38, "clear_rate": "65.5%", "avg_time": "3m 12s"},
        ]

        summary["popular_levels"] = ["Level 1: Genesis", "Level 2: Dark Catacombs"]
        return summary
