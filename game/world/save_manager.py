"""
GameForge Save/Load State Manager Module.
Handles persistent state saving, slot management, auto-backups, state restoration, and reset.
"""

from typing import Any, Dict, List, Optional
from models.save_state import SaveFile, SaveMetadata, GameProgressData
from models.player import PlayerState
from repositories.save_repository import SaveRepository
from utils.logging_utils import GameLogger


class SaveManager:
    """Manages game save slots, backups, and restores."""

    def __init__(self) -> None:
        self.repository: SaveRepository = SaveRepository()

    def create_save(
        self,
        project_id: str,
        slot_number: int,
        player_state: PlayerState,
        level_id: str = "lvl-genesis-1",
        save_name: str = "AutoSave"
    ) -> SaveFile:
        """Create or overwrite a save slot for a project."""
        metadata = SaveMetadata(
            slot_number=slot_number,
            save_name=save_name,
            player_level=player_state.level,
            play_time_seconds=player_state.stats.distance_traveled,
            current_level_name=level_id,
        )

        save_file = SaveFile(
            project_id=project_id,
            metadata=metadata,
            player_state=player_state,
            current_level_id=level_id,
        )

        saved = self.repository.save(save_file)
        GameLogger.info(f"Saved game state for project '{project_id}' in slot {slot_number}", category="SAVE_SYSTEM")
        return saved

    def load_save(self, project_id: str, slot_number: int) -> Optional[SaveFile]:
        """Load save file from slot."""
        return self.repository.get_by_slot(project_id, slot_number)

    def backup_save(self, save_id: str) -> Optional[str]:
        """Create a backup of a save file."""
        return self.repository.create_backup(save_id)
