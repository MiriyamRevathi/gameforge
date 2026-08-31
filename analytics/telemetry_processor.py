"""
GameForge Telemetry Processor Module.
Processes play session metrics, death location aggregations, enemy defeat statistics, and score distributions.
"""

from typing import Any, Dict, List, Optional
from models.analytics import SessionTelemetry, LevelPerformance, EnemyDefeatMetric
from repositories.analytics_repository import AnalyticsRepository


class TelemetryProcessor:
    """Processes raw telemetry data into aggregated analytics metrics."""

    def __init__(self) -> None:
        self.repository: AnalyticsRepository = AnalyticsRepository()

    def record_session(self, telemetry: SessionTelemetry) -> SessionTelemetry:
        """Save a new play session telemetry record."""
        return self.repository.save(telemetry)

    def generate_summary(self) -> Dict[str, Any]:
        """Generate high-level aggregated performance metrics."""
        sessions = self.repository.get_all()
        total_sessions = len(sessions)
        total_play_time = self.repository.total_play_time()
        avg_duration = self.repository.average_session_duration()
        total_deaths = self.repository.total_deaths()
        total_kills = self.repository.total_enemies_killed()

        completion_count = sum(1 for s in sessions if s.completed_level)
        completion_rate = (completion_count / total_sessions * 100.0) if total_sessions > 0 else 0.0

        return {
            "total_play_sessions": total_sessions,
            "total_play_time_seconds": total_play_time,
            "avg_session_duration_seconds": avg_duration,
            "total_deaths": total_deaths,
            "total_enemies_defeated": total_kills,
            "completion_rate_percent": round(completion_rate, 1),
        }
