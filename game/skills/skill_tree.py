"""
GameForge Skill Tree Engine Module.
Manages skill unlocks, prerequisite validation, stamina costs, and active skill execution.
"""

from typing import Any, Dict, List, Optional, Tuple
from models.skills import Skill, SkillNode, SkillType, CharacterClass
from utils.logging_utils import GameLogger


class SkillTreeManager:
    """Manages skill tree progression for Warrior, Mage, and Rogue classes."""

    def __init__(self, character_class: str = CharacterClass.WARRIOR.value) -> None:
        self.character_class: str = character_class
        self.nodes: Dict[str, SkillNode] = {}
        self.active_cooldowns: Dict[str, float] = {}
        self._init_class_skill_tree()

    def _init_class_skill_tree(self) -> None:
        """Seed skills for warrior, mage, or rogue."""
        s1 = Skill(name="Power Slash", description="Heavy melee strike dealing 180% physical damage.", stamina_cost=15.0, cooldown_seconds=3.0, damage_multiplier=1.8, icon="💥", id="skill-power-slash")
        s2 = Skill(name="Shield Wall", description="Raise shield to gain +25 defense for 10 seconds.", skill_type=SkillType.ACTIVE_BUFF.value, stamina_cost=25.0, cooldown_seconds=12.0, buff_defense=25, icon="🛡️", id="skill-shield-wall")
        s3 = Skill(name="Whirlwind", description="Spin attack dealing area-of-effect damage to nearby enemies.", stamina_cost=40.0, cooldown_seconds=8.0, damage_multiplier=2.5, required_level=5, icon="🌀", id="skill-whirlwind")

        self.nodes[s1.id] = SkillNode(skill=s1, is_unlocked=True)
        self.nodes[s2.id] = SkillNode(skill=s2, is_unlocked=False, prerequisite_skill_ids=[s1.id])
        self.nodes[s3.id] = SkillNode(skill=s3, is_unlocked=False, prerequisite_skill_ids=[s1.id, s2.id])

    def unlock_skill(self, skill_id: str, player_level: int) -> bool:
        """Unlock skill node if prerequisites and level requirements are satisfied."""
        if skill_id not in self.nodes:
            return False

        node = self.nodes[skill_id]
        if node.is_unlocked:
            return True

        if player_level < node.skill.required_level:
            GameLogger.warning(f"Player level {player_level} is too low to unlock '{node.skill.name}'", category="SKILL")
            return False

        # Verify prerequisites
        for req_id in node.prerequisite_skill_ids:
            if req_id in self.nodes and not self.nodes[req_id].is_unlocked:
                GameLogger.warning(f"Prerequisite skill ID '{req_id}' not unlocked for '{node.skill.name}'", category="SKILL")
                return False

        node.is_unlocked = True
        GameLogger.info(f"Unlocked skill '{node.skill.name}'!", category="SKILL")
        return True

    def use_skill(self, skill_id: str, current_stamina: float) -> Tuple[bool, float, Dict[str, Any]]:
        """Use active skill. Returns (success, new_stamina, skill_effects_dict)."""
        if skill_id not in self.nodes:
            return False, current_stamina, {}

        node = self.nodes[skill_id]
        if not node.is_unlocked:
            return False, current_stamina, {}

        if self.active_cooldowns.get(skill_id, 0.0) > 0:
            return False, current_stamina, {}

        if current_stamina < node.skill.stamina_cost:
            return False, current_stamina, {}

        new_stamina = current_stamina - node.skill.stamina_cost
        self.active_cooldowns[skill_id] = node.skill.cooldown_seconds

        effects = {
            "skill_name": node.skill.name,
            "damage_multiplier": node.skill.damage_multiplier,
            "buff_defense": node.skill.buff_defense,
            "heal_amount": node.skill.heal_amount,
        }
        GameLogger.info(f"Cast skill '{node.skill.name}'!", category="SKILL")
        return True, new_stamina, effects

    def update_cooldowns(self, delta_time: float) -> None:
        """Update active skill cooldown timers."""
        for skill_id in list(self.active_cooldowns.keys()):
            if self.active_cooldowns[skill_id] > 0:
                self.active_cooldowns[skill_id] = max(0.0, self.active_cooldowns[skill_id] - delta_time)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "character_class": self.character_class,
            "nodes": {k: v.to_dict() for k, v in self.nodes.items()},
            "active_cooldowns": self.active_cooldowns,
        }
