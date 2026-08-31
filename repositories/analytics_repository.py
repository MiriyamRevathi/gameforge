"""
GameForge Analytics Repository Module.
Handles telemetry logging, play session metrics, and analytics storage.
"""

from typing import Any, Dict, List, Optional
from config import Config
from models.analytics import SessionTelemetry, LevelPerformance, EnemyDefeatMetric, DeathMetric
from repositories.base_repository import BaseRepository


class AnalyticsRepository(BaseRepository[SessionTelemetry]):
    """Repository for managing telemetry session metrics."""

    def __init__(self) -> None:
        super().__init__(Config.ANALYTICS_DIR, SessionTelemetry)

    def get_by_project(self, project_id: str) -> List[SessionTelemetry]:
        """Return all telemetry records for a project."""
        return [s for s in self.get_all() if s.project_id == project_id]

    def total_play_time(self) -> float:
        """Calculate total play time across all sessions in seconds."""
        return sum(s.duration_seconds for s in self.get_all())

    def average_session_duration(self) -> float:
        """Calculate average session duration in seconds."""
        sessions = self.get_all()
        if not sessions:
            return 0.0
        return sum(s.duration_seconds for s in sessions) / len(sessions)

    def total_deaths(self) -> int:
        """Calculate total deaths across all sessions."""
        return sum(s.death_count for s in self.get_all())

    def total_enemies_killed(self) -> int:
        """Calculate total enemies killed across all sessions."""
        return sum(s.enemies_killed for s in self.get_all())
