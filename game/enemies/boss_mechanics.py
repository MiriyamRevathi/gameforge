"""
GameForge Boss Fight Mechanics Module.
Manages multi-phase boss state transitions, health percentage thresholds, and special abilities.
"""

from typing import Any, Dict, List, Optional
from models.enemy import EnemyState, BossPhase, EnemyType
from utils.logging_utils import GameLogger


class BossMechanics:
    """Controls multi-stage boss encounters and enrage mechanics."""

    def __init__(self, boss_enemy: EnemyState) -> None:
        self.boss: EnemyState = boss_enemy
        if not self.boss.boss_phases:
            self._setup_default_phases()

    def _setup_default_phases(self) -> None:
        """Create default 3-phase boss fight progression."""
        self.boss.boss_phases = [
            BossPhase(phase_number=1, health_threshold_percent=100.0, damage_multiplier=1.0, speed_multiplier=1.0, special_attack_name="Ground Slam"),
            BossPhase(phase_number=2, health_threshold_percent=50.0, damage_multiplier=1.3, speed_multiplier=1.2, special_attack_name="Fire Wave"),
            BossPhase(phase_number=3, health_threshold_percent=20.0, damage_multiplier=1.8, speed_multiplier=1.5, special_attack_name="Enraged Berserk"),
        ]

    def update_boss_phase(self) -> int:
        """Check boss health and advance phase if threshold is crossed."""
        if not self.boss.is_active or self.boss.stats.max_health <= 0:
            return self.boss.current_boss_phase

        health_percent = (self.boss.stats.health / self.boss.stats.max_health) * 100.0

        for phase in sorted(self.boss.boss_phases, key=lambda p: p.phase_number, reverse=True):
            if health_percent <= phase.health_threshold_percent:
                if self.boss.current_boss_phase != phase.phase_number:
                    self.boss.current_boss_phase = phase.phase_number
                    self.boss.stats.damage = int(self.boss.stats.damage * phase.damage_multiplier)
                    self.boss.stats.move_speed *= phase.speed_multiplier
                    GameLogger.info(f"Boss '{self.boss.name}' entered Phase {phase.phase_number}! Special: {phase.special_attack_name}", category="BOSS")
                break
        return self.boss.current_boss_phase
