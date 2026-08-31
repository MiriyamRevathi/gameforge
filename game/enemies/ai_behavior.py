"""
GameForge Enemy AI Behavior Module.
Implements Finite State Machine decision trees for Basic, Fast, Heavy, Ranged, and Boss enemy AI.
"""

from typing import Any, Dict, Optional, Tuple
from models.enemy import EnemyState, EnemyAIState, EnemyType
from models.player import PlayerState
from utils.vector import Vector2D


class EnemyAIBehavior:
    """Decision engine for Enemy AI state transitions."""

    def __init__(self, enemy: EnemyState) -> None:
        self.enemy: EnemyState = enemy

    def update_ai(self, player: Optional[PlayerState], delta_time: float) -> str:
        """Evaluate AI decision tree and return new state string."""
        if not self.enemy.is_active or self.enemy.stats.health <= 0:
            self.enemy.ai_state = EnemyAIState.DEAD.value
            return self.enemy.ai_state

        if not player or player.health <= 0:
            self.enemy.ai_state = EnemyAIState.IDLE.value
            return self.enemy.ai_state

        # Calculate distance to player
        dist_to_player = self.enemy.position.distance_to(player.movement.position)

        # Update attack cooldown timer
        if self.enemy.last_attack_time > 0:
            self.enemy.last_attack_time = max(0.0, self.enemy.last_attack_time - delta_time)

        # State Machine Transitions
        if dist_to_player <= self.enemy.stats.attack_range:
            if self.enemy.last_attack_time <= 0:
                self.enemy.ai_state = EnemyAIState.ATTACK.value
                self.enemy.last_attack_time = self.enemy.stats.attack_cooldown
            else:
                self.enemy.ai_state = EnemyAIState.IDLE.value

        elif dist_to_player <= self.enemy.stats.detection_radius:
            self.enemy.ai_state = EnemyAIState.CHASE.value
            # Steer towards player
            direction = player.movement.position.subtract(self.enemy.position).normalize()
            self.enemy.velocity.x = direction.x * self.enemy.stats.move_speed
            self.enemy.facing_right = (direction.x >= 0)

        else:
            self.enemy.ai_state = EnemyAIState.PATROL.value
            # Patrol back and forth
            if self.enemy.facing_right:
                self.enemy.velocity.x = self.enemy.stats.move_speed
            else:
                self.enemy.velocity.x = -self.enemy.stats.move_speed

        return self.enemy.ai_state
