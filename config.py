"""
GameForge Configuration Module
Defines settings, storage locations, game engine defaults, and runtime variables.
"""

import os
from pathlib import Path


class Config:
    """Base application configuration."""
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "gameforge-secret-key-development-2026-secure-hash")
    DEBUG: bool = True
    TESTING: bool = False
    
    # Project Root and Paths
    BASE_DIR: Path = Path(__file__).resolve().parent
    STORAGE_DIR: Path = BASE_DIR / "storage"
    PROJECTS_DIR: Path = STORAGE_DIR / "projects"
    LEVELS_DIR: Path = STORAGE_DIR / "levels"
    SAVES_DIR: Path = STORAGE_DIR / "saves"
    ANALYTICS_DIR: Path = STORAGE_DIR / "analytics"
    LEADERBOARD_DIR: Path = STORAGE_DIR / "leaderboard"
    LOGS_DIR: Path = STORAGE_DIR / "logs"
    PRESETS_DIR: Path = STORAGE_DIR / "presets"
    BACKUPS_DIR: Path = STORAGE_DIR / "backups"
    
    # Application Info
    APP_NAME: str = "GameForge"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "Full-Stack Browser Game Development & Engine Platform"
    
    # Server Defaults
    HOST: str = "127.0.0.1"
    PORT: int = 5000
    
    # Engine Defaults
    DEFAULT_CANVAS_WIDTH: int = 1024
    DEFAULT_CANVAS_HEIGHT: int = 576
    DEFAULT_TARGET_FPS: int = 60
    MAX_ENTITIES: int = 500
    GRAVITY: float = 980.0  # pixels / s^2
    TILE_SIZE: int = 32
    
    # Game Balance Defaults
    PLAYER_BASE_HEALTH: int = 100
    PLAYER_BASE_STAMINA: int = 100
    PLAYER_BASE_SPEED: float = 200.0
    PLAYER_BASE_JUMP_FORCE: float = 450.0
    
    # Enemy Balance Defaults
    BASIC_ENEMY_HEALTH: int = 50
    BASIC_ENEMY_SPEED: float = 80.0
    BASIC_ENEMY_DAMAGE: int = 10
    
    FAST_ENEMY_HEALTH: int = 30
    FAST_ENEMY_SPEED: float = 160.0
    FAST_ENEMY_DAMAGE: int = 5
    
    HEAVY_ENEMY_HEALTH: int = 150
    HEAVY_ENEMY_SPEED: float = 40.0
    HEAVY_ENEMY_DAMAGE: int = 25
    
    RANGED_ENEMY_HEALTH: int = 40
    RANGED_ENEMY_SPEED: float = 90.0
    RANGED_ENEMY_DAMAGE: int = 12
    
    BOSS_ENEMY_HEALTH: int = 500
    BOSS_ENEMY_SPEED: float = 70.0
    BOSS_ENEMY_DAMAGE: int = 30
    
    # Analytics & Telemetry
    ENABLE_TELEMETRY: bool = True
    MAX_RECENT_LOGS: int = 1000
    ANALYTICS_FLUSH_INTERVAL: int = 10  # seconds
    
    # Safety & Limits
    MAX_PROJECT_NAME_LENGTH: int = 64
    MAX_SAVE_SLOTS: int = 10
    MAX_ITEMS_PER_INVENTORY: int = 30

    @classmethod
    def ensure_directories(cls) -> None:
        """Ensure all required persistence storage directories exist."""
        directories = [
            cls.STORAGE_DIR,
            cls.PROJECTS_DIR,
            cls.LEVELS_DIR,
            cls.SAVES_DIR,
            cls.ANALYTICS_DIR,
            cls.LEADERBOARD_DIR,
            cls.LOGS_DIR,
            cls.PRESETS_DIR,
            cls.BACKUPS_DIR,
        ]
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)


class DevelopmentConfig(Config):
    """Development environment specific configuration."""
    DEBUG = True


class TestingConfig(Config):
    """Testing environment specific configuration."""
    TESTING = True
    DEBUG = False
    STORAGE_DIR = Config.BASE_DIR / "storage_test"


class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
