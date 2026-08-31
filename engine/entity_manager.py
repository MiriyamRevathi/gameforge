"""
GameForge Entity Manager Module.
Handles entity pool lifecycle, active entity iteration, spatial indexing, and tag lookup.
"""

from typing import Any, Dict, List, Optional
from models.enemy import EnemyState
from models.player import PlayerState
from utils.security_utils import SecurityUtils


class EntityManager:
    """Manages active game entities in the engine scene graph."""

    def __init__(self) -> None:
        self.player: Optional[PlayerState] = None
        self.enemies: Dict[str, EnemyState] = {}
        self.entities_by_tag: Dict[str, List[str]] = {}

    def set_player(self, player: PlayerState) -> None:
        """Assign active player entity."""
        self.player = player

    def add_enemy(self, enemy: EnemyState) -> str:
        """Add enemy entity to manager."""
        if not enemy.id:
            enemy.id = SecurityUtils.generate_uuid()
        self.enemies[enemy.id] = enemy

        tag = enemy.enemy_type
        if tag not in self.entities_by_tag:
            self.entities_by_tag[tag] = []
        if enemy.id not in self.entities_by_tag[tag]:
            self.entities_by_tag[tag].append(enemy.id)
        return enemy.id

    def remove_enemy(self, enemy_id: str) -> bool:
        """Remove enemy entity by ID."""
        if enemy_id in self.enemies:
            enemy = self.enemies.pop(enemy_id)
            tag = enemy.enemy_type
            if tag in self.entities_by_tag and enemy_id in self.entities_by_tag[tag]:
                self.entities_by_tag[tag].remove(enemy_id)
            return True
        return False

    def get_active_enemies(self) -> List[EnemyState]:
        """Return list of active non-dead enemies."""
        return [e for e in self.enemies.values() if e.is_active]

    def get_enemy_count(self) -> int:
        """Return count of active enemies."""
        return len(self.get_active_enemies())

    def clear(self) -> None:
        """Clear all entities."""
        self.player = None
        self.enemies.clear()
        self.entities_by_tag.clear()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "player": self.player.to_dict() if self.player else None,
            "enemies": [e.to_dict() for e in self.enemies.values()],
            "active_enemy_count": self.get_enemy_count(),
        }
