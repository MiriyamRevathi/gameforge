"""
GameForge Combat Service Module.
Service layer for processing server-side combat requests and updating player/enemy health records.
"""

from typing import Any, Dict
from game.combat.combat_calculator import CombatCalculator
from models.combat import CombatRequest, CombatResult
from utils.logging_utils import GameLogger


class CombatService:
    """Service layer for resolving combat interactions."""

    @staticmethod
    def process_attack(payload: Dict[str, Any]) -> Dict[str, Any]:
        """Process combat request payload and return combat result dictionary."""
        request = CombatRequest.from_dict(payload)
        result = CombatCalculator.calculate_damage(request)
        GameLogger.info(
            f"Combat attack processed: {request.attacker_id} -> {request.target_id} | Final Damage: {result.final_damage}",
            category="COMBAT"
        )
        return result.to_dict()
