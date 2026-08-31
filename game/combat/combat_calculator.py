"""
GameForge Combat Calculator Module.
Provides mathematical damage formulas, critical hit chance evaluation, armor mitigation, and hit results.
"""

from models.combat import CombatRequest, CombatResult, DamageType
from utils.math_utils import MathUtils


class CombatCalculator:
    """Calculates server-side combat outcomes and damage reduction."""

    @staticmethod
    def calculate_damage(request: CombatRequest) -> CombatResult:
        """Calculate final damage taking into account defense, armor, critical rolls, and damage types."""
        raw_damage = request.base_damage

        # Critical Hit Roll
        is_critical = MathUtils.roll_chance(request.crit_chance)
        if is_critical:
            raw_damage = int(raw_damage * request.crit_multiplier)

        # Defense mitigation formula: final = raw * (100 / (100 + defense))
        if request.damage_type == DamageType.TRUE_DAMAGE.value:
            final_damage = raw_damage
        else:
            defense = max(0, request.target_defense)
            mitigation_factor = 100.0 / (100.0 + defense)
            final_damage = max(1, int(raw_damage * mitigation_factor))

        return CombatResult(
            attacker_id=request.attacker_id,
            target_id=request.target_id,
            raw_damage=raw_damage,
            final_damage=final_damage,
            is_critical=is_critical,
            is_fatal=False,
            damage_type=request.damage_type,
        )
