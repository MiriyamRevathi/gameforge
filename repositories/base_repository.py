"""
GameForge Generic Base Repository Module.
Handles atomic file-based persistence for domain models.
"""

from pathlib import Path
from typing import Any, Dict, Generic, List, Optional, Type, TypeVar
from models.base_model import BaseModel
from utils.json_utils import JSONSerializer
from utils.logging_utils import GameLogger

T = TypeVar("T", bound=BaseModel)


class BaseRepository(Generic[T]):
    """Generic atomic JSON file repository."""

    def __init__(self, storage_directory: Path, model_class: Type[T]) -> None:
        """Initialize repository with storage path and target model class."""
        self.storage_directory: Path = Path(storage_directory)
        self.model_class: Type[T] = model_class
        self.storage_directory.mkdir(parents=True, exist_ok=True)

    def _get_file_path(self, entity_id: str) -> Path:
        """Return file path for entity ID."""
        safe_id = entity_id.replace("/", "_").replace("\\", "_")
        return self.storage_directory / f"{safe_id}.json"

    def get_by_id(self, entity_id: str) -> Optional[T]:
        """Load single entity by ID from JSON file."""
        file_path = self._get_file_path(entity_id)
        if not file_path.exists():
            return None
        try:
            data = JSONSerializer.load_file(file_path)
            if not data:
                return None
            return self.model_class.from_dict(data)
        except Exception as err:
            GameLogger.error(
                f"Failed to load {self.model_class.__name__} ID '{entity_id}': {str(err)}",
                category="REPOSITORY"
            )
            return None

    def get_all(self) -> List[T]:
        """Load all entities from storage directory."""
        entities: List[T] = []
        if not self.storage_directory.exists():
            return entities

        for file_path in self.storage_directory.glob("*.json"):
            try:
                data = JSONSerializer.load_file(file_path)
                if data:
                    entity = self.model_class.from_dict(data)
                    entities.append(entity)
            except Exception as err:
                GameLogger.warning(
                    f"Skipping corrupt file {file_path.name}: {str(err)}",
                    category="REPOSITORY"
                )
        return entities

    def save(self, entity: T) -> T:
        """Atomically save entity to JSON file."""
        if not entity.id:
            raise ValueError(f"Cannot save {self.model_class.__name__} without an ID.")
        
        entity.update_timestamp()
        file_path = self._get_file_path(entity.id)
        data = entity.to_dict()
        JSONSerializer.save_file(file_path, data)
        GameLogger.debug(f"Saved {self.model_class.__name__} ID '{entity.id}'", category="REPOSITORY")
        return entity

    def delete(self, entity_id: str) -> bool:
        """Delete entity file by ID."""
        file_path = self._get_file_path(entity_id)
        if file_path.exists():
            try:
                file_path.unlink()
                GameLogger.info(f"Deleted {self.model_class.__name__} ID '{entity_id}'", category="REPOSITORY")
                return True
            except OSError as err:
                GameLogger.error(f"Failed to delete ID '{entity_id}': {str(err)}", category="REPOSITORY")
                return False
        return False

    def exists(self, entity_id: str) -> bool:
        """Check if entity file exists."""
        return self._get_file_path(entity_id).exists()

    def count(self) -> int:
        """Return count of entities in repository."""
        return len(list(self.storage_directory.glob("*.json")))

    def clear_all(self) -> int:
        """Delete all entities in repository."""
        count = 0
        for file_path in self.storage_directory.glob("*.json"):
            try:
                file_path.unlink()
                count += 1
            except OSError:
                pass
        return count
