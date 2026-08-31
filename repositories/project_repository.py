"""
GameForge Project Repository Module.
Handles persistent storage and queries for Game Projects.
"""

from typing import List, Optional
from config import Config
from models.project import Project, Genre
from repositories.base_repository import BaseRepository


class ProjectRepository(BaseRepository[Project]):
    """Repository for managing Project entities."""

    def __init__(self) -> None:
        super().__init__(Config.PROJECTS_DIR, Project)

    def get_published(self) -> List[Project]:
        """Return list of published projects."""
        return [p for p in self.get_all() if p.published]

    def get_by_genre(self, genre: str) -> List[Project]:
        """Return list of projects matching specified genre."""
        return [p for p in self.get_all() if p.settings.genre.lower() == genre.lower()]

    def search_by_name(self, query: str) -> List[Project]:
        """Search projects by name string."""
        q = query.lower()
        return [p for p in self.get_all() if q in p.name.lower() or q in p.description.lower()]

    def duplicate_project(self, project_id: str, new_name: str) -> Optional[Project]:
        """Duplicate an existing project under a new ID and title."""
        original = self.get_by_id(project_id)
        if not original:
            return None

        cloned_dict = original.to_dict()
        cloned_dict["id"] = None
        cloned_dict["name"] = new_name
        cloned_dict["play_count"] = 0
        cloned_dict["published"] = False

        cloned_project = Project.from_dict(cloned_dict)
        return self.save(cloned_project)
