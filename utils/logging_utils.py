"""
GameForge Logging Utility.
Provides custom application logging, event stream tracking, and debug logs.
"""

import sys
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from config import Config


class GameLogger:
    """Central application and developer debug logger."""

    _logger: Optional[logging.Logger] = None
    _in_memory_logs: List[Dict[str, Any]] = []
    _max_in_memory: int = 1000

    @classmethod
    def get_logger(cls) -> logging.Logger:
        """Get or initialize the application logger instance."""
        if cls._logger is None:
            cls._setup_logger()
        return cls._logger  # type: ignore

    @classmethod
    def _setup_logger(cls) -> None:
        """Set up file and stream handlers for application logging."""
        Config.ensure_directories()
        log_file = Config.LOGS_DIR / "gameforge.log"

        logger = logging.getLogger("GameForge")
        logger.setLevel(logging.DEBUG if Config.DEBUG else logging.INFO)
        logger.handlers.clear()

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_format = logging.Formatter("[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s")
        console_handler.setFormatter(console_format)
        logger.addHandler(console_handler)

        # File handler
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_format = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "module": "%(module)s", "message": "%(message)s"}'
        )
        file_handler.setFormatter(file_format)
        logger.addHandler(file_handler)

        cls._logger = logger

    @classmethod
    def info(cls, message: str, category: str = "SYSTEM", data: Optional[Dict[str, Any]] = None) -> None:
        """Log info level message and append to memory buffer."""
        cls.get_logger().info(f"[{category}] {message}")
        cls._add_memory_log("INFO", message, category, data)

    @classmethod
    def warning(cls, message: str, category: str = "SYSTEM", data: Optional[Dict[str, Any]] = None) -> None:
        """Log warning level message and append to memory buffer."""
        cls.get_logger().warning(f"[{category}] {message}")
        cls._add_memory_log("WARNING", message, category, data)

    @classmethod
    def error(cls, message: str, category: str = "SYSTEM", data: Optional[Dict[str, Any]] = None) -> None:
        """Log error level message and append to memory buffer."""
        cls.get_logger().error(f"[{category}] {message}")
        cls._add_memory_log("ERROR", message, category, data)

    @classmethod
    def debug(cls, message: str, category: str = "DEBUG", data: Optional[Dict[str, Any]] = None) -> None:
        """Log debug level message and append to memory buffer."""
        cls.get_logger().debug(f"[{category}] {message}")
        cls._add_memory_log("DEBUG", message, category, data)

    @classmethod
    def _add_memory_log(
        cls,
        level: str,
        message: str,
        category: str,
        data: Optional[Dict[str, Any]] = None
    ) -> None:
        """Append log record to in-memory ring buffer for live developer dashboard."""
        record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level,
            "category": category,
            "message": message,
            "data": data or {},
        }
        cls._in_memory_logs.append(record)
        if len(cls._in_memory_logs) > cls._max_in_memory:
            cls._in_memory_logs.pop(0)

    @classmethod
    def get_recent_logs(cls, limit: int = 100, level: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieve recent in-memory log entries for developer dashboard."""
        logs = cls._in_memory_logs
        if level:
            logs = [l for l in logs if l["level"].upper() == level.upper()]
        return logs[-limit:]

    @classmethod
    def clear_memory_logs(cls) -> None:
        """Clear the in-memory log buffer."""
        cls._in_memory_logs.clear()
