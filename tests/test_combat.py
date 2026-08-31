"""
Unit tests for Combat calculations and Damage formulas.
"""

from game.combat.combat_calculator import CombatCalculator
from models.combat import CombatRequest, DamageType


def test_combat_damage_calculation():
    """Test damage reduction formula."""
    req = CombatRequest(
        attacker_id="player-1",
        target_id="enemy-1",
        base_damage=50,
        target_defense=10,
        crit_chance=0.0,  # disable crit for deterministic test
    )

    result = CombatCalculator.calculate_damage(req)
    assert result.final_damage < 50
    assert result.final_damage > 0
