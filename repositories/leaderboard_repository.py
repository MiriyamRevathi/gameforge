"""
GameForge Leaderboard Repository Module.
Handles high score records, sorting, filtering, and rank generation.
"""

from typing import Any, Dict, List, Optional
from pathlib import Path
from config import Config
from utils.json_utils import JSONSerializer
from utils.security_utils import SecurityUtils


class LeaderboardRecord:
    """Represents a single leaderboard entry."""

    def __init__(
        self,
        player_name: str,
        score: int,
        level_name: str = "Level 1: Genesis",
        completion_time_seconds: float = 0.0,
        project_id: str = "proj-shadow-realm",
        timestamp: Optional[str] = None,
        id: Optional[str] = None
    ) -> None:
        self.id: str = id if id else SecurityUtils.generate_uuid()
        self.player_name: str = str(player_name)
        self.score: int = int(score)
        self.level_name: str = str(level_name)
        self.completion_time_seconds: float = float(completion_time_seconds)
        self.project_id: str = str(project_id)
        from datetime import datetime
        self.timestamp: str = timestamp if timestamp else datetime.utcnow().isoformat()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "player_name": self.player_name,
            "score": self.score,
            "level_name": self.level_name,
            "completion_time_seconds": self.completion_time_seconds,
            "project_id": self.project_id,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "LeaderboardRecord":
        if not isinstance(data, dict):
            return cls(player_name="Hero", score=0)
        return cls(
            player_name=data.get("player_name", "Hero"),
            score=data.get("score", 0),
            level_name=data.get("level_name", "Level 1: Genesis"),
            completion_time_seconds=data.get("completion_time_seconds", 0.0),
            project_id=data.get("project_id", "proj-shadow-realm"),
            timestamp=data.get("timestamp"),
            id=data.get("id"),
        )


class LeaderboardRepository:
    """Repository for managing high score leaderboard files."""

    def __init__(self) -> None:
        self.file_path: Path = Config.LEADERBOARD_DIR / "leaderboard.json"
        Config.LEADERBOARD_DIR.mkdir(parents=True, exist_ok=True)

    def _load_all(self) -> List[LeaderboardRecord]:
        if not self.file_path.exists():
            return self._init_default_records()
        try:
            data_list = JSONSerializer.load_file(self.file_path, default=[])
            return [LeaderboardRecord.from_dict(item) for item in data_list]
        except Exception:
            return self._init_default_records()

    def _save_all(self, records: List[LeaderboardRecord]) -> None:
        data = [r.to_dict() for r in records]
        JSONSerializer.save_file(self.file_path, data)

    def _init_default_records(self) -> List[LeaderboardRecord]:
        defaults = [
          LeaderboardRecord(player_name="ShadowNinja", score=98500, level_name="Level 3: Inferno", completion_time_seconds=145.2),
          LeaderboardRecord(player_name="CyberKnight", score=84200, level_name="Level 3: Inferno", completion_time_seconds=180.5),
          LeaderboardRecord(player_name="DragonSlayer", score=76000, level_name="Level 2: Catacombs", completion_time_seconds=210.0),
          LeaderboardRecord(player_name="PixelHero", score=62400, level_name="Level 2: Catacombs", completion_time_seconds=195.8),
          LeaderboardRecord(player_name="VaporWave", score=45100, level_name="Level 1: Genesis", completion_time_seconds=98.4),
        ]
        self._save_all(defaults)
        return defaults

    def get_top_scores(self, limit: int = 10, project_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Return top scores sorted by score descending, with rank numbers."""
        records = self._load_all()
        if project_id:
            records = [r for r in records if r.project_id == project_id]

        sorted_records = sorted(records, key=lambda r: r.score, reverse=True)[:limit]

        result = []
        for idx, rec in enumerate(sorted_records, start=1):
            d = rec.to_dict()
            d["rank"] = idx
            result.append(d)
        return result

    def add_score(
        self,
        player_name: str,
        score: int,
        level_name: str = "Level 1",
        completion_time_seconds: float = 0.0,
        project_id: str = "proj-shadow-realm"
    ) -> LeaderboardRecord:
        """Add new high score entry to leaderboard."""
        records = self._load_all()
        new_record = LeaderboardRecord(
            player_name=player_name,
            score=score,
            level_name=level_name,
            completion_time_seconds=completion_time_seconds,
            project_id=project_id,
        )
        records.append(new_record)
        self._save_all(records)
        return new_record
