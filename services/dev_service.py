"""
GameForge Developer Debug Service Module.
Provides live diagnostic data streams, entity inspection, FPS metrics, and event log tracking.
"""

from typing import Any, Dict, List
from diagnostics.error_logger import ErrorLogger
from services.engine_service import EngineService


class DevService:
    """Service layer for developer diagnostics and live inspection."""

    def __init__(self) -> None:
        self.engine_service: EngineService = EngineService()

    def get_live_metrics(self, project_id: str = "proj-shadow-realm") -> Dict[str, Any]:
        """Return live metrics snapshot for developer dashboard."""
        engine_state = self.engine_service.step_simulation(project_id, delta_time=0.0)
        logs = ErrorLogger.get_recent_logs(limit=25)

        return {
            "engine_state": engine_state.get("state", "Running"),
            "target_fps": engine_state.get("target_fps", 60),
            "frame_count": engine_state.get("frame_count", 0),
            "elapsed_time": engine_state.get("elapsed_time", 0.0),
            "particles_active": engine_state.get("particles_count", 0),
            "recent_logs": logs,
        }
