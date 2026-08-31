"""
GameForge Weapon System Module.
Defines weapon attack ranges, swing arcs, attack cooldowns, and projectile velocities.
"""

from typing import Any, Dict, Optional
from models.item import Weapon, EquipmentSlot


class WeaponSystem:
    """Manages weapon attack patterns and cooldowns."""

    def __init__(self, active_weapon: Optional[Weapon] = None) -> None:
        self.active_weapon: Weapon = active_weapon if active_weapon else Weapon(name="Iron Sword", damage=15)
        self.cooldown_timer: float = 0.0

    def can_attack(self) -> bool:
        """Check if weapon cooldown has expired."""
        return self.cooldown_timer <= 0.0

    def trigger_attack(self) -> float:
        """Trigger attack and reset cooldown timer. Returns attack damage."""
        if not self.can_attack():
            return 0.0
        # Cooldown = 1.0 / attack_speed
        self.cooldown_timer = 1.0 / max(0.1, self.active_weapon.attack_speed)
        return float(self.active_weapon.damage)

    def update_cooldown(self, delta_time: float) -> None:
        """Update cooldown timer."""
        if self.cooldown_timer > 0.0:
            self.cooldown_timer = max(0.0, self.cooldown_timer - delta_time)
