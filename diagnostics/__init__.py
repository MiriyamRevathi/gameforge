"""
GameForge System Diagnostics Package.
Provides system health monitoring, memory/FPS simulation, error log tracking, and diagnostic reports.
"""

from diagnostics.health_checker import HealthChecker
from diagnostics.error_logger import ErrorLogger

__all__ = [
    "HealthChecker",
    "ErrorLogger",
]
