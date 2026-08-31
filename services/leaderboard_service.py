"""
GameForge Leaderboard Service Module.
Service layer for submitting high scores, ranking queries, and leaderboard filtering.
"""

from typing import Any, Dict, List, Optional
from repositories.leaderboard_repository import LeaderboardRepository


class LeaderboardService:
    """Service layer for leaderboards."""

    def __init__(self) -> None:
        self.repository: LeaderboardRepository = LeaderboardRepository()

    def get_top_leaderboard(self, limit: int = 10, project_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Return top leaderboard entries."""
        return self.repository.get_top_scores(limit=limit, project_id=project_id)

    def submit_score(
        self,
        player_name: str,
        score: int,
        level_name: str = "Level 1",
        time_seconds: float = 0.0,
        project_id: str = "proj-shadow-realm"
    ) -> Dict[str, Any]:
        """Submit high score to leaderboard."""
        record = self.repository.add_score(player_name, score, level_name, time_seconds, project_id)
        return record.to_dict()
