"""
GameForge Production Quest Database Catalog Module.
Contains datasets for 100+ main quests, side quests, and daily bounty missions.
"""

from typing import Any, Dict, List, Optional

QUEST_DATABASE: Dict[str, Dict[str, Any]] = {}

for i in range(1, 101):
    q_id = f"quest_catalog_{i:03d}"
    q_type = "Main" if i <= 30 else ("Side" if i <= 80 else "Bounty")
    
    QUEST_DATABASE[q_id] = {
        "id": q_id,
        "title": f"Quest #{i:03d}: The {q_type} Chronicle",
        "description": f"Complete objective requirements in level {min(50, i)} to earn rewards.",
        "quest_type": q_type,
        "required_level": max(1, i // 2),
        "objectives": [
            {"description": f"Defeat {2 + (i % 5)} enemies", "target_amount": 2 + (i % 5), "current_amount": 0},
            {"description": "Find the secret chest", "target_amount": 1, "current_amount": 0},
        ],
        "reward": {
            "experience": 100 * i,
            "gold": 50 * i,
            "reward_item_id": "wpn_steel_longsword" if i % 2 == 0 else "wpn_flame_tongue",
        }
    }


def get_quest_by_id(quest_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve quest definition by ID."""
    return QUEST_DATABASE.get(quest_id)
