"""
GameForge Repositories Package.
Provides atomic file-based JSON data access layer for domain entities.
"""

from repositories.base_repository import BaseRepository
from repositories.project_repository import ProjectRepository
from repositories.level_repository import LevelRepository
from repositories.save_repository import SaveRepository
from repositories.analytics_repository import AnalyticsRepository
from repositories.leaderboard_repository import LeaderboardRepository
from repositories.admin_repository import AdminRepository
from repositories.preset_repository import PresetRepository

__all__ = [
    "BaseRepository",
    "ProjectRepository",
    "LevelRepository",
    "SaveRepository",
    "AnalyticsRepository",
    "LeaderboardRepository",
    "AdminRepository",
    "PresetRepository",
]
