"""
GameForge Engine Service Module.
Coordinates game engine instances, level execution, and state simulation.
"""

from typing import Any, Dict, Optional
from engine.game_engine import GameEngine, EngineState
from repositories.level_repository import LevelRepository
from repositories.project_repository import ProjectRepository
from utils.logging_utils import GameLogger


class EngineService:
    """Service layer controlling active game engine sessions."""

    _active_engines: Dict[str, GameEngine] = {}

    def __init__(self) -> None:
        self.project_repo: ProjectRepository = ProjectRepository()
        self.level_repo: LevelRepository = LevelRepository()

    def get_or_create_engine(self, project_id: str) -> GameEngine:
        """Get or initialize a game engine for a project."""
        if project_id not in EngineService._active_engines:
            project = self.project_repo.get_by_id(project_id)
            target_fps = project.settings.canvas.target_fps if project else 60
            engine = GameEngine(target_fps=target_fps)

            # Auto load active level
            level_id = project.active_level_id if project and project.active_level_id else "lvl-genesis-1"
            level = self.level_repo.get_by_id(level_id)
            if level:
                engine.load_level(level)

            EngineService._active_engines[project_id] = engine
            GameLogger.info(f"Initialized new GameEngine instance for project '{project_id}'", category="ENGINE")

        return EngineService._active_engines[project_id]

    def step_simulation(self, project_id: str, delta_time: float = 0.016) -> Dict[str, Any]:
        """Step engine forward and return state dict."""
        engine = self.get_or_create_engine(project_id)
        engine.update(delta_time)
        return engine.to_dict()

    def pause_engine(self, project_id: str) -> Dict[str, Any]:
        """Pause engine simulation."""
        engine = self.get_or_create_engine(project_id)
        engine.pause()
        return engine.to_dict()

    def resume_engine(self, project_id: str) -> Dict[str, Any]:
        """Resume engine simulation."""
        engine = self.get_or_create_engine(project_id)
        engine.resume()
        return engine.to_dict()

    def restart_engine(self, project_id: str) -> Dict[str, Any]:
        """Restart engine simulation."""
        engine = self.get_or_create_engine(project_id)
        engine.restart()
        return engine.to_dict()
