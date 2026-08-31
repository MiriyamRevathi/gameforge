"""
GameForge Error Logger Module.
Retrieves and filters recent error and warning logs for the developer dashboard.
"""

from typing import Any, Dict, List, Optional
from utils.logging_utils import GameLogger


class ErrorLogger:
    """Aggregates and exposes developer error logs."""

    @staticmethod
    def get_recent_logs(limit: int = 100, level: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieve recent in-memory log entries."""
        return GameLogger.get_recent_logs(limit=limit, level=level)

    @staticmethod
    def clear_logs() -> None:
        """Clear log buffer."""
        GameLogger.clear_memory_logs()
