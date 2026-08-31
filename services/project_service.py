"""
GameForge Project Service Module.
Handles project CRUD, configuration updates, duplication, settings validation, and exports.
"""

from typing import Any, Dict, List, Optional
from models.project import Project, ProjectSettings, Genre, Difficulty
from repositories.project_repository import ProjectRepository
from repositories.level_repository import LevelRepository
from utils.validation import Validator, ValidationError
from utils.logging_utils import GameLogger


class ProjectService:
    """Business logic service for managing GameForge Projects."""

    def __init__(self) -> None:
        self.project_repo: ProjectRepository = ProjectRepository()
        self.level_repo: LevelRepository = LevelRepository()

    def get_all_projects(self) -> List[Project]:
        """Return all projects."""
        return self.project_repo.get_all()

    def get_project_by_id(self, project_id: str) -> Optional[Project]:
        """Retrieve single project by ID."""
        return self.project_repo.get_by_id(project_id)

    def create_project(self, payload: Dict[str, Any]) -> Project:
        """Create and validate a new GameForge project."""
        name = Validator.validate_string(payload.get("name"), "name", min_length=2, max_length=64)
        description = Validator.validate_string(payload.get("description", ""), "description", required=False, max_length=500)
        genre = payload.get("genre", Genre.ACTION_RPG.value)
        difficulty = payload.get("difficulty", Difficulty.MEDIUM.value)

        project = Project(
            name=name,
            description=description,
            settings=ProjectSettings(genre=genre, difficulty=difficulty),
        )

        saved = self.project_repo.save(project)
        GameLogger.info(f"Created project '{saved.name}' (ID: {saved.id})", category="PROJECT")
        return saved

    def update_project_config(self, project_id: str, config_payload: Dict[str, Any]) -> Optional[Project]:
        """Update settings for an existing project."""
        project = self.project_repo.get_by_id(project_id)
        if not project:
            return None

        if "name" in config_payload:
            project.name = Validator.validate_string(config_payload["name"], "name", min_length=2, max_length=64)
        if "description" in config_payload:
            project.description = str(config_payload["description"])
        if "genre" in config_payload:
            project.settings.genre = str(config_payload["genre"])
        if "difficulty" in config_payload:
            project.settings.difficulty = str(config_payload["difficulty"])
        if "fps" in config_payload:
            project.settings.canvas.target_fps = Validator.validate_int(config_payload["fps"], "fps", min_val=30, max_val=120)

        saved = self.project_repo.save(project)
        GameLogger.info(f"Updated config for project ID '{project_id}'", category="PROJECT")
        return saved

    def duplicate_project(self, project_id: str, new_name: str) -> Optional[Project]:
        """Duplicate existing project under new name."""
        return self.project_repo.duplicate_project(project_id, new_name)

    def delete_project(self, project_id: str) -> bool:
        """Delete project by ID."""
        return self.project_repo.delete(project_id)

    def export_project_config(self, project_id: str) -> Optional[Dict[str, Any]]:
        """Export project dictionary for backup or configuration sharing."""
        project = self.project_repo.get_by_id(project_id)
        if not project:
            return None
        return project.to_dict()
