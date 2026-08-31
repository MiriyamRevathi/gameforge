"""
Unit tests for GameForge repositories layer.
"""

from repositories.project_repository import ProjectRepository
from repositories.level_repository import LevelRepository
from models.project import Project
from models.level import LevelConfig


def test_project_repository(tmp_path):
    """Test saving, retrieving, and deleting projects from repository."""
    repo = ProjectRepository()
    repo.storage_directory = tmp_path

    p = Project(name="Repo Test Project")
    saved = repo.save(p)
    assert saved.id is not None

    loaded = repo.get_by_id(saved.id)
    assert loaded is not None
    assert loaded.name == "Repo Test Project"

    deleted = repo.delete(saved.id)
    assert deleted
    assert repo.get_by_id(saved.id) is None


def test_level_repository(tmp_path):
    """Test level repository save and query."""
    repo = LevelRepository()
    repo.storage_directory = tmp_path

    level = LevelConfig(name="Repo Level Test", level_number=10)
    saved = repo.save(level)

    loaded = repo.get_by_id(saved.id)
    assert loaded is not None
    assert loaded.level_number == 10
