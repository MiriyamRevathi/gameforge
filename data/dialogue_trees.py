"""
GameForge Production Dialogue Trees & Quest Scripts Catalog Module.
Contains interactive NPC dialogue nodes, player choices, quest givers, and shopkeeper dialogue trees.
"""

from typing import Any, Dict, List, Optional

DIALOGUE_TREES: Dict[str, Dict[str, Any]] = {}

for i in range(1, 101):
    npc_id = f"npc_dialogue_{i:03d}"
    role = "Quest Giver" if i % 3 == 0 else ("Merchant" if i % 3 == 1 else "Elder")
    
    DIALOGUE_TREES[npc_id] = {
        "id": npc_id,
        "name": f"NPC Character #{i} ({role})",
        "role": role,
        "portrait": "🧙‍♂️" if role == "Elder" else ("🧝‍♂️" if role == "Quest Giver" else "🧑‍🌾"),
        "dialogue_nodes": [
            {
                "id": f"node_{i}_1",
                "npc_text": f"Greetings traveler! Welcome to village #{i}. What brings you here?",
                "choices": [
                    {"text": "I am seeking main story quests.", "next_node_id": f"node_{i}_2", "quest_trigger_id": f"quest_{i}_main"},
                    {"text": "Show me your trading goods.", "next_node_id": f"node_{i}_3", "quest_trigger_id": None},
                    {"text": "Farewell.", "next_node_id": None, "quest_trigger_id": None},
                ]
            },
            {
                "id": f"node_{i}_2",
                "npc_text": f"The nearby dungeons are infested with monsters! Please clear Level {i} for us.",
                "choices": [
                    {"text": "I accept the task!", "next_node_id": None, "quest_trigger_id": f"quest_{i}_accept"},
                    {"text": "I am not prepared yet.", "next_node_id": None, "quest_trigger_id": None},
                ]
            },
            {
                "id": f"node_{i}_3",
                "npc_text": "Take a look at my finest crafted weapons and potions!",
                "choices": [
                    {"text": "Open Shop", "next_node_id": None, "quest_trigger_id": "open_shop"},
                ]
            }
        ]
    }


def get_npc_dialogue(npc_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve NPC dialogue tree dictionary."""
    return DIALOGUE_TREES.get(npc_id)
