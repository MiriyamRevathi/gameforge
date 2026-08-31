"""
GameForge Save/Load State Models Module.
Defines SaveFile, SaveMetadata, GameProgressData, SaveBackup.
"""

from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from models.player import PlayerState


class SaveMetadata:
    """Header information for a save slot file."""

    def __init__(
        self,
        slot_number: int = 1,
        save_name: str = "AutoSave Slot 1",
        player_level: int = 1,
        play_time_seconds: float = 0.0,
        current_level_name: str = "Level 1: Genesis",
        game_version: str = "1.0.0"
    ) -> None:
        self.slot_number: int = int(slot_number)
        self.save_name: str = str(save_name)
        self.player_level: int = int(player_level)
        self.play_time_seconds: float = float(play_time_seconds)
        self.current_level_name: str = str(current_level_name)
        self.game_version: str = str(game_version)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "slot_number": self.slot_number,
            "save_name": self.save_name,
            "player_level": self.player_level,
            "play_time_seconds": self.play_time_seconds,
            "current_level_name": self.current_level_name,
            "game_version": self.game_version,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SaveMetadata":
        if not isinstance(data, dict):
            return cls()
        return cls(
            slot_number=data.get("slot_number", 1),
            save_name=data.get("save_name", "AutoSave Slot 1"),
            player_level=data.get("player_level", 1),
            play_time_seconds=data.get("play_time_seconds", 0.0),
            current_level_name=data.get("current_level_name", "Level 1: Genesis"),
            game_version=data.get("game_version", "1.0.0"),
        )


class GameProgressData:
    """Comprehensive snapshot of game progress."""

    def __init__(
        self,
        completed_level_ids: Optional[List[str]] = None,
        unlocked_achievement_ids: Optional[List[str]] = None,
        active_quest_ids: Optional[List[str]] = None,
        completed_quest_ids: Optional[List[str]] = None,
        high_score: int = 0
    ) -> None:
        self.completed_level_ids: List[str] = completed_level_ids if completed_level_ids is not None else []
        self.unlocked_achievement_ids: List[str] = unlocked_achievement_ids if unlocked_achievement_ids is not None else []
        self.active_quest_ids: List[str] = active_quest_ids if active_quest_ids is not None else []
        self.completed_quest_ids: List[str] = completed_quest_ids if completed_quest_ids is not None else []
        self.high_score: int = int(high_score)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "completed_level_ids": self.completed_level_ids,
            "unlocked_achievement_ids": self.unlocked_achievement_ids,
            "active_quest_ids": self.active_quest_ids,
            "completed_quest_ids": self.completed_quest_ids,
            "high_score": self.high_score,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GameProgressData":
        if not isinstance(data, dict):
            return cls()
        return cls(
            completed_level_ids=data.get("completed_level_ids", []),
            unlocked_achievement_ids=data.get("unlocked_achievement_ids", []),
            active_quest_ids=data.get("active_quest_ids", []),
            completed_quest_ids=data.get("completed_quest_ids", []),
            high_score=data.get("high_score", 0),
        )


class SaveBackup:
    """Backup record of a save file."""

    def __init__(self, backup_id: str, timestamp: str, save_file_id: str) -> None:
        self.backup_id: str = backup_id
        self.timestamp: str = timestamp
        self.save_file_id: str = save_file_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "backup_id": self.backup_id,
            "timestamp": self.timestamp,
            "save_file_id": self.save_file_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SaveBackup":
        if not isinstance(data, dict):
            return cls("bk-1", "", "")
        return cls(
            backup_id=data.get("backup_id", "bk-1"),
            timestamp=data.get("timestamp", ""),
            save_file_id=data.get("save_file_id", ""),
        )


class SaveFile(BaseModel):
    """Complete persistent Game Save File model."""

    def __init__(
        self,
        project_id: str,
        metadata: Optional[SaveMetadata] = None,
        player_state: Optional[PlayerState] = None,
        progress: Optional[GameProgressData] = None,
        current_level_id: Optional[str] = None,
        inventory_items: Optional[List[Dict[str, Any]]] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.project_id: str = project_id
        self.metadata: SaveMetadata = metadata if metadata else SaveMetadata()
        self.player_state: PlayerState = player_state if player_state else PlayerState()
        self.progress: GameProgressData = progress if progress else GameProgressData()
        self.current_level_id: Optional[str] = current_level_id
        self.inventory_items: List[Dict[str, Any]] = inventory_items if inventory_items is not None else []

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "project_id": self.project_id,
            "metadata": self.metadata.to_dict(),
            "player_state": self.player_state.to_dict(),
            "progress": self.progress.to_dict(),
            "current_level_id": self.current_level_id,
            "inventory_items": self.inventory_items,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SaveFile":
        if not isinstance(data, dict):
            raise ValueError("SaveFile.from_dict requires a dictionary.")
        return cls(
            project_id=data.get("project_id", "proj-shadow-realm"),
            metadata=SaveMetadata.from_dict(data.get("metadata", {})),
            player_state=PlayerState.from_dict(data.get("player_state", {})),
            progress=GameProgressData.from_dict(data.get("progress", {})),
            current_level_id=data.get("current_level_id"),
            inventory_items=data.get("inventory_items", []),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
