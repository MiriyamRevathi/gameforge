"""
GameForge NPC & Dialogue Models Module.
Defines NPC, DialogueNode, DialogueChoice, ShopItem.
"""

from typing import Any, Dict, List, Optional
from models.base_model import BaseModel


class DialogueChoice:
    """Player response choice in NPC dialogue tree."""

    def __init__(self, text: str, next_node_id: Optional[str] = None, quest_trigger_id: Optional[str] = None) -> None:
        self.text: str = str(text)
        self.next_node_id: Optional[str] = next_node_id
        self.quest_trigger_id: Optional[str] = quest_trigger_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "next_node_id": self.next_node_id,
            "quest_trigger_id": self.quest_trigger_id,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DialogueChoice":
        if not isinstance(data, dict):
            return cls("Goodbye")
        return cls(
            text=data.get("text", "Goodbye"),
            next_node_id=data.get("next_node_id"),
            quest_trigger_id=data.get("quest_trigger_id"),
        )


class DialogueNode:
    """Single dialogue step from NPC."""

    def __init__(
        self,
        id: str,
        npc_text: str,
        choices: Optional[List[DialogueChoice]] = None
    ) -> None:
        self.id: str = str(id)
        self.npc_text: str = str(npc_text)
        self.choices: List[DialogueChoice] = choices if choices is not None else []

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "npc_text": self.npc_text,
            "choices": [c.to_dict() for c in self.choices],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DialogueNode":
        if not isinstance(data, dict):
            return cls("node-1", "Hello traveler!")
        return cls(
            id=data.get("id", "node-1"),
            npc_text=data.get("npc_text", "Hello traveler!"),
            choices=[DialogueChoice.from_dict(c) for c in data.get("choices", [])],
        )


class NPC(BaseModel):
    """Non-Player Character model."""

    def __init__(
        self,
        name: str,
        role: str = "Quest Giver",
        portrait_icon: str = "🧙‍♂️",
        dialogue_nodes: Optional[List[DialogueNode]] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.role: str = role
        self.portrait_icon: str = portrait_icon
        self.dialogue_nodes: List[DialogueNode] = dialogue_nodes if dialogue_nodes is not None else []

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "role": self.role,
            "portrait_icon": self.portrait_icon,
            "dialogue_nodes": [d.to_dict() for d in self.dialogue_nodes],
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "NPC":
        if not isinstance(data, dict):
            raise ValueError("NPC.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Elder Gareth"),
            role=data.get("role", "Quest Giver"),
            portrait_icon=data.get("portrait_icon", "🧙‍♂️"),
            dialogue_nodes=[DialogueNode.from_dict(d) for d in data.get("dialogue_nodes", [])],
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
