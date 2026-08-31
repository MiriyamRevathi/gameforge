"""
GameForge Save Service Module.
Service layer for save/load file management, backups, and restores.
"""

from typing import Any, Dict, List, Optional
from game.world.save_manager import SaveManager
from models.save_state import SaveFile
from models.player import PlayerState


class SaveService:
    """Service layer for save system."""

    def __init__(self) -> None:
        self.manager: SaveManager = SaveManager()

    def create_save_slot(self, project_id: str, slot_number: int, player_state: PlayerState) -> SaveFile:
        """Create a save slot."""
        return self.manager.create_save(project_id, slot_number, player_state)

    def load_save_slot(self, project_id: str, slot_number: int) -> Optional[SaveFile]:
        """Load a save slot."""
        return self.manager.load_save(project_id, slot_number)

    def backup_save(self, save_id: str) -> Optional[str]:
        """Backup save file."""
        return self.manager.backup_save(save_id)
