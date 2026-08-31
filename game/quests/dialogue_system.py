"""
GameForge Dialogue Engine Module.
Navigates interactive NPC dialogue trees, choice branches, and quest triggers.
"""

from typing import Any, Dict, List, Optional
from models.npc import NPC, DialogueNode, DialogueChoice


class DialogueSystem:
    """NPC Dialogue tree navigator."""

    def __init__(self, npc: Optional[NPC] = None) -> None:
        self.npc: Optional[NPC] = npc
        self.current_node_id: Optional[str] = None
        if self.npc and self.npc.dialogue_nodes:
            self.current_node_id = self.npc.dialogue_nodes[0].id

    def get_current_node(self) -> Optional[DialogueNode]:
        """Return current dialogue node object."""
        if not self.npc or not self.current_node_id:
            return None
        for node in self.npc.dialogue_nodes:
            if node.id == self.current_node_id:
                return node
        return None

    def select_choice(self, choice_index: int) -> Optional[DialogueNode]:
        """Advance dialogue tree using selected choice index."""
        current = self.get_current_node()
        if not current or not (0 <= choice_index < len(current.choices)):
            return None

        choice = current.choices[choice_index]
        if choice.next_node_id:
            self.current_node_id = choice.next_node_id
            return self.get_current_node()

        return None
