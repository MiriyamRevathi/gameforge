"""
GameForge Production Achievement Database Catalog Module.
Contains datasets for 80+ trophies, speedrunner badges, combat milestones, and collection achievements.
"""

from typing import Any, Dict, List, Optional

ACHIEVEMENT_DATABASE: Dict[str, Dict[str, Any]] = {}

for i in range(1, 81):
    ach_id = f"ach_catalog_{i:03d}"
    cat = "Combat" if i <= 25 else ("Progression" if i <= 50 else ("Collection" if i <= 70 else "Speedrun"))
    
    ACHIEVEMENT_DATABASE[ach_id] = {
        "id": ach_id,
        "title": f"Trophy #{i:03d}: {cat} Master",
        "description": f"Achieve landmark milestone #{i} in GameForge engine platform.",
        "category": cat,
        "trigger": "enemies_defeated" if cat == "Combat" else ("level_completed" if cat == "Progression" else "items_collected"),
        "icon": "🏆" if cat == "Progression" else ("⚔️" if cat == "Combat" else "💰"),
        "required_count": 5 * i,
        "reward_score": 100 * i,
    }


def get_achievement_by_id(ach_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve achievement metadata by ID."""
    return ACHIEVEMENT_DATABASE.get(ach_id)
