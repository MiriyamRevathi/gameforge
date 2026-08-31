"""
GameForge Player System Manager Module.
Handles player state updates, experience curve math, stamina regeneration, respawns, and stats calculations.
"""

import math
from typing import Any, Dict, Optional
from models.player import PlayerState, PlayerStats
from utils.logging_utils import GameLogger


class PlayerManager:
    """Manages player lifecycle events and progression logic."""

    def __init__(self, player_state: Optional[PlayerState] = None) -> None:
        self.player: PlayerState = player_state if player_state else PlayerState()

    def update(self, delta_time: float) -> None:
        """Per-frame player state update (stamina regen, etc.)."""
        if self.player.stamina < self.player.max_stamina:
            self.player.regen_stamina(delta_time, rate=15.0)

    def process_level_up(self) -> bool:
        """Check if experience satisfies level up threshold."""
        needed_exp = self.calculate_required_exp(self.player.level)
        if self.player.experience >= needed_exp:
            self.player.level += 1
            self.player.experience -= needed_exp
            self.player.max_health += 25
            self.player.health = self.player.max_health
            self.player.max_stamina += 10.0
            self.player.stamina = self.player.max_stamina
            self.player.attributes.strength += 3
            self.player.attributes.defense += 2
            GameLogger.info(f"Player '{self.player.name}' reached Level {self.player.level}!", category="PLAYER")
            return True
        return False

    @staticmethod
    def calculate_required_exp(level: int) -> int:
        """Calculate required experience points for a given level using power curve formula."""
        return int(100 * math.pow(1.4, level - 1))

    def respawn_at_checkpoint(self, checkpoint_x: float = 64.0, checkpoint_y: float = 400.0) -> None:
        """Respawn player at checkpoint location after death."""
        self.player.movement.position.set(checkpoint_x, checkpoint_y)
        self.player.movement.velocity.set(0.0, 0.0)
        self.player.health = self.player.max_health
        self.player.stamina = self.player.max_stamina
        GameLogger.info(f"Respawned player at checkpoint ({checkpoint_x}, {checkpoint_y})", category="PLAYER")

    def grant_rewards(self, exp: int, score: int) -> Dict[str, Any]:
        """Award experience and score to player."""
        self.player.add_score(score)
        leveled_up = self.player.add_experience(exp)
        return {
            "exp_gained": exp,
            "score_gained": score,
            "leveled_up": leveled_up,
            "current_level": self.player.level,
        }
