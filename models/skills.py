"""
GameForge Skill & Ability Models Module.
Defines Skill, SkillType, SkillNode, CharacterClass, SkillTreeConfig.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel


class SkillType(str, Enum):
    """Categories of skills."""
    ACTIVE_ATTACK = "Active Attack"
    ACTIVE_BUFF = "Active Buff"
    ACTIVE_UTILITY = "Active Utility"
    PASSIVE_BOOST = "Passive Boost"


class CharacterClass(str, Enum):
    """Player character class archetypes."""
    WARRIOR = "Warrior"
    MAGE = "Mage"
    ROGUE = "Rogue"
    PALADIN = "Paladin"


class Skill(BaseModel):
    """Skill definition model."""

    def __init__(
        self,
        name: str,
        description: str = "",
        skill_type: str = SkillType.ACTIVE_ATTACK.value,
        character_class: str = CharacterClass.WARRIOR.value,
        stamina_cost: float = 20.0,
        cooldown_seconds: float = 5.0,
        damage_multiplier: float = 1.5,
        buff_defense: int = 0,
        heal_amount: int = 0,
        required_level: int = 1,
        icon: str = "⚡",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.description: str = description
        self.skill_type: str = skill_type
        self.character_class: str = character_class
        self.stamina_cost: float = float(stamina_cost)
        self.cooldown_seconds: float = float(cooldown_seconds)
        self.damage_multiplier: float = float(damage_multiplier)
        self.buff_defense: int = int(buff_defense)
        self.heal_amount: int = int(heal_amount)
        self.required_level: int = int(required_level)
        self.icon: str = icon

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "description": self.description,
            "skill_type": self.skill_type,
            "character_class": self.character_class,
            "stamina_cost": self.stamina_cost,
            "cooldown_seconds": self.cooldown_seconds,
            "damage_multiplier": self.damage_multiplier,
            "buff_defense": self.buff_defense,
            "heal_amount": self.heal_amount,
            "required_level": self.required_level,
            "icon": self.icon,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Skill":
        if not isinstance(data, dict):
            raise ValueError("Skill.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Basic Strike"),
            description=data.get("description", ""),
            skill_type=data.get("skill_type", SkillType.ACTIVE_ATTACK.value),
            character_class=data.get("character_class", CharacterClass.WARRIOR.value),
            stamina_cost=data.get("stamina_cost", 20.0),
            cooldown_seconds=data.get("cooldown_seconds", 5.0),
            damage_multiplier=data.get("damage_multiplier", 1.5),
            buff_defense=data.get("buff_defense", 0),
            heal_amount=data.get("heal_amount", 0),
            required_level=data.get("required_level", 1),
            icon=data.get("icon", "⚡"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class SkillNode:
    """Skill Tree node item with prerequisites."""

    def __init__(
        self,
        skill: Optional[Skill] = None,
        is_unlocked: bool = False,
        prerequisite_skill_ids: Optional[List[str]] = None
    ) -> None:
        self.skill: Skill = skill if skill else Skill(name="Basic Slash")
        self.is_unlocked: bool = bool(is_unlocked)
        self.prerequisite_skill_ids: List[str] = prerequisite_skill_ids if prerequisite_skill_ids is not None else []

    def to_dict(self) -> Dict[str, Any]:
        return {
            "skill": self.skill.to_dict(),
            "is_unlocked": self.is_unlocked,
            "prerequisite_skill_ids": self.prerequisite_skill_ids,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SkillNode":
        if not isinstance(data, dict):
            return cls()
        return cls(
            skill=Skill.from_dict(data.get("skill", {})),
            is_unlocked=data.get("is_unlocked", False),
            prerequisite_skill_ids=data.get("prerequisite_skill_ids", []),
        )
