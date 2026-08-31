"""
GameForge Combat Models Module.
Defines CombatRequest, CombatResult, DamageType, AttackType, HitBox, CombatStats.
"""

from enum import Enum
from typing import Any, Dict, Optional
from models.base_model import BaseModel
from utils.vector import Vector2D


class DamageType(str, Enum):
    """Combat damage categories."""
    PHYSICAL = "Physical"
    MAGICAL = "Magical"
    FIRE = "Fire"
    ICE = "Ice"
    LIGHTNING = "Lightning"
    TRUE_DAMAGE = "True Damage"


class AttackType(str, Enum):
    """Types of attacks."""
    MELEE = "Melee"
    RANGED = "Ranged"
    AREA_OF_EFFECT = "Area of Effect"
    PROJECTILE = "Projectile"
    SPECIAL = "Special"


class HitBox:
    """Bounding rectangle for hit detection."""

    def __init__(
        self,
        position: Optional[Vector2D] = None,
        width: float = 32.0,
        height: float = 32.0,
        offset_x: float = 0.0,
        offset_y: float = 0.0
    ) -> None:
        self.position: Vector2D = position if position else Vector2D(0.0, 0.0)
        self.width: float = float(width)
        self.height: float = float(height)
        self.offset_x: float = float(offset_x)
        self.offset_y: float = float(offset_y)

    def get_world_x(self) -> float:
        return self.position.x + self.offset_x

    def get_world_y(self) -> float:
        return self.position.y + self.offset_y

    def intersects(self, other: "HitBox") -> bool:
        """Check AABB intersection with another HitBox."""
        return (
            self.get_world_x() < other.get_world_x() + other.width and
            self.get_world_x() + self.width > other.get_world_x() and
            self.get_world_y() < other.get_world_y() + other.height and
            self.get_world_y() + self.height > other.get_world_y()
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "width": self.width,
            "height": self.height,
            "offset_x": self.offset_x,
            "offset_y": self.offset_y,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "HitBox":
        if not isinstance(data, dict):
            return cls()
        return cls(
            position=Vector2D.from_dict(data.get("position", {})),
            width=data.get("width", 32.0),
            height=data.get("height", 32.0),
            offset_x=data.get("offset_x", 0.0),
            offset_y=data.get("offset_y", 0.0),
        )


class CombatStats:
    """Summary of combat performance."""

    def __init__(
        self,
        total_attacks: int = 0,
        hits_landed: int = 0,
        critical_hits: int = 0,
        total_damage_dealt: int = 0,
        total_damage_mitigated: int = 0
    ) -> None:
        self.total_attacks: int = int(total_attacks)
        self.hits_landed: int = int(hits_landed)
        self.critical_hits: int = int(critical_hits)
        self.total_damage_dealt: int = int(total_damage_dealt)
        self.total_damage_mitigated: int = int(total_damage_mitigated)

    def hit_accuracy(self) -> float:
        if self.total_attacks == 0:
            return 0.0
        return (self.hits_landed / self.total_attacks) * 100.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total_attacks": self.total_attacks,
            "hits_landed": self.hits_landed,
            "critical_hits": self.critical_hits,
            "total_damage_dealt": self.total_damage_dealt,
            "total_damage_mitigated": self.total_damage_mitigated,
            "accuracy": self.hit_accuracy(),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CombatStats":
        if not isinstance(data, dict):
            return cls()
        return cls(
            total_attacks=data.get("total_attacks", 0),
            hits_landed=data.get("hits_landed", 0),
            critical_hits=data.get("critical_hits", 0),
            total_damage_dealt=data.get("total_damage_dealt", 0),
            total_damage_mitigated=data.get("total_damage_mitigated", 0),
        )


class CombatRequest:
    """Data payload for executing a server-side combat calculation."""

    def __init__(
        self,
        attacker_id: str,
        target_id: str,
        base_damage: int,
        attack_type: str = AttackType.MELEE.value,
        damage_type: str = DamageType.PHYSICAL.value,
        crit_chance: float = 5.0,
        crit_multiplier: float = 1.5,
        target_defense: int = 0
    ) -> None:
        self.attacker_id: str = attacker_id
        self.target_id: str = target_id
        self.base_damage: int = int(base_damage)
        self.attack_type: str = attack_type
        self.damage_type: str = damage_type
        self.crit_chance: float = float(crit_chance)
        self.crit_multiplier: float = float(crit_multiplier)
        self.target_defense: int = int(target_defense)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "attacker_id": self.attacker_id,
            "target_id": self.target_id,
            "base_damage": self.base_damage,
            "attack_type": self.attack_type,
            "damage_type": self.damage_type,
            "crit_chance": self.crit_chance,
            "crit_multiplier": self.crit_multiplier,
            "target_defense": self.target_defense,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CombatRequest":
        if not isinstance(data, dict):
            raise ValueError("CombatRequest.from_dict requires a dictionary.")
        return cls(
            attacker_id=data.get("attacker_id", "player-1"),
            target_id=data.get("target_id", "enemy-1"),
            base_damage=data.get("base_damage", 10),
            attack_type=data.get("attack_type", AttackType.MELEE.value),
            damage_type=data.get("damage_type", DamageType.PHYSICAL.value),
            crit_chance=data.get("crit_chance", 5.0),
            crit_multiplier=data.get("crit_multiplier", 1.5),
            target_defense=data.get("target_defense", 0),
        )


class CombatResult(BaseModel):
    """Result of a combat attack resolution."""

    def __init__(
        self,
        attacker_id: str,
        target_id: str,
        raw_damage: int,
        final_damage: int,
        is_critical: bool = False,
        is_fatal: bool = False,
        damage_type: str = DamageType.PHYSICAL.value,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.attacker_id: str = attacker_id
        self.target_id: str = target_id
        self.raw_damage: int = int(raw_damage)
        self.final_damage: int = int(final_damage)
        self.is_critical: bool = bool(is_critical)
        self.is_fatal: bool = bool(is_fatal)
        self.damage_type: str = damage_type

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "attacker_id": self.attacker_id,
            "target_id": self.target_id,
            "raw_damage": self.raw_damage,
            "final_damage": self.final_damage,
            "is_critical": self.is_critical,
            "is_fatal": self.is_fatal,
            "damage_type": self.damage_type,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CombatResult":
        if not isinstance(data, dict):
            raise ValueError("CombatResult.from_dict requires a dictionary.")
        return cls(
            attacker_id=data.get("attacker_id", "player-1"),
            target_id=data.get("target_id", "enemy-1"),
            raw_damage=data.get("raw_damage", 10),
            final_damage=data.get("final_damage", 8),
            is_critical=data.get("is_critical", False),
            is_fatal=data.get("is_fatal", False),
            damage_type=data.get("damage_type", DamageType.PHYSICAL.value),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
