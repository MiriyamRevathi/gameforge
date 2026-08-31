"""
GameForge Save Repository Module.
Handles persistent storage, backups, and restores for SaveFile entities.
"""

from typing import Dict, List, Optional
from datetime import datetime
from config import Config
from models.save_state import SaveFile
from repositories.base_repository import BaseRepository
from utils.json_utils import JSONSerializer
from utils.logging_utils import GameLogger


class SaveRepository(BaseRepository[SaveFile]):
    """Repository for managing SaveFile entities."""

    def __init__(self) -> None:
        super().__init__(Config.SAVES_DIR, SaveFile)
        self.backups_dir = Config.BACKUPS_DIR
        self.backups_dir.mkdir(parents=True, exist_ok=True)

    def get_by_project(self, project_id: str) -> List[SaveFile]:
        """Return all save files for a specific project."""
        return [s for s in self.get_all() if s.project_id == project_id]

    def get_by_slot(self, project_id: str, slot_number: int) -> Optional[SaveFile]:
        """Return save file for a given project and slot number."""
        for s in self.get_all():
            if s.project_id == project_id and s.metadata.slot_number == slot_number:
                return s
        return None

    def create_backup(self, save_id: str) -> Optional[str]:
        """Create a backup snapshot of a save file."""
        save_file = self.get_by_id(save_id)
        if not save_file:
            return None

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"backup_{save_id}_{timestamp}.json"
        backup_path = self.backups_dir / backup_filename

        data = save_file.to_dict()
        JSONSerializer.save_file(backup_path, data)
        GameLogger.info(f"Created save backup: {backup_filename}", category="SAVE_SYSTEM")
        return str(backup_path)

    def list_backups(self) -> List[Dict[str, str]]:
        """List all available backup snapshots."""
        backups = []
        for path in self.backups_dir.glob("backup_*.json"):
            backups.append({
                "filename": path.name,
                "created_at": datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
                "path": str(path),
            })
        return sorted(backups, key=lambda b: b["created_at"], reverse=True)
