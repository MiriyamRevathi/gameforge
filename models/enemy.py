"""
GameForge Enemy Models Module.
Defines EnemyState, EnemyType, EnemyAIState, EnemyStats, EnemyPatrolNode, BossPhase.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from utils.vector import Vector2D


class EnemyType(str, Enum):
    """Enemy classifications."""
    BASIC = "Basic"
    FAST = "Fast"
    HEAVY = "Heavy"
    RANGED = "Ranged"
    BOSS = "Boss"


class EnemyAIState(str, Enum):
    """AI Finite State Machine states."""
    IDLE = "Idle"
    PATROL = "Patrol"
    CHASE = "Chase"
    ATTACK = "Attack"
    HURT = "Hurt"
    RETREAT = "Retreat"
    DEAD = "Dead"


class EnemyStats:
    """Base stats for enemies."""

    def __init__(
        self,
        health: int = 50,
        max_health: int = 50,
        damage: int = 10,
        defense: int = 2,
        move_speed: float = 80.0,
        detection_radius: float = 200.0,
        attack_range: float = 40.0,
        attack_cooldown: float = 1.2,
        exp_reward: int = 25,
        score_reward: int = 100
    ) -> None:
        self.health: int = int(health)
        self.max_health: int = int(max_health)
        self.damage: int = int(damage)
        self.defense: int = int(defense)
        self.move_speed: float = float(move_speed)
        self.detection_radius: float = float(detection_radius)
        self.attack_range: float = float(attack_range)
        self.attack_cooldown: float = float(attack_cooldown)
        self.exp_reward: int = int(exp_reward)
        self.score_reward: int = int(score_reward)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "health": self.health,
            "max_health": self.max_health,
            "damage": self.damage,
            "defense": self.defense,
            "move_speed": self.move_speed,
            "detection_radius": self.detection_radius,
            "attack_range": self.attack_range,
            "attack_cooldown": self.attack_cooldown,
            "exp_reward": self.exp_reward,
            "score_reward": self.score_reward,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnemyStats":
        if not isinstance(data, dict):
            return cls()
        return cls(
            health=data.get("health", 50),
            max_health=data.get("max_health", 50),
            damage=data.get("damage", 10),
            defense=data.get("defense", 2),
            move_speed=data.get("move_speed", 80.0),
            detection_radius=data.get("detection_radius", 200.0),
            attack_range=data.get("attack_range", 40.0),
            attack_cooldown=data.get("attack_cooldown", 1.2),
            exp_reward=data.get("exp_reward", 25),
            score_reward=data.get("score_reward", 100),
        )


class EnemyPatrolNode:
    """Waypoints for enemy patrol state."""

    def __init__(self, position: Optional[Vector2D] = None, wait_time: float = 1.0) -> None:
        self.position: Vector2D = position if position else Vector2D(0.0, 0.0)
        self.wait_time: float = float(wait_time)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "wait_time": self.wait_time,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnemyPatrolNode":
        if not isinstance(data, dict):
            return cls()
        return cls(
            position=Vector2D.from_dict(data.get("position", {})),
            wait_time=data.get("wait_time", 1.0),
        )


class BossPhase:
    """Special phase configuration for boss enemies."""

    def __init__(
        self,
        phase_number: int = 1,
        health_threshold_percent: float = 100.0,
        damage_multiplier: float = 1.0,
        speed_multiplier: float = 1.0,
        special_attack_name: str = "Ground Slam"
    ) -> None:
        self.phase_number: int = int(phase_number)
        self.health_threshold_percent: float = float(health_threshold_percent)
        self.damage_multiplier: float = float(damage_multiplier)
        self.speed_multiplier: float = float(speed_multiplier)
        self.special_attack_name: str = str(special_attack_name)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "phase_number": self.phase_number,
            "health_threshold_percent": self.health_threshold_percent,
            "damage_multiplier": self.damage_multiplier,
            "speed_multiplier": self.speed_multiplier,
            "special_attack_name": self.special_attack_name,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BossPhase":
        if not isinstance(data, dict):
            return cls()
        return cls(
            phase_number=data.get("phase_number", 1),
            health_threshold_percent=data.get("health_threshold_percent", 100.0),
            damage_multiplier=data.get("damage_multiplier", 1.0),
            speed_multiplier=data.get("speed_multiplier", 1.0),
            special_attack_name=data.get("special_attack_name", "Ground Slam"),
        )


class EnemyState(BaseModel):
    """Complete Enemy instance model."""

    def __init__(
        self,
        name: str = "Goblin Scout",
        enemy_type: str = EnemyType.BASIC.value,
        ai_state: str = EnemyAIState.IDLE.value,
        position: Optional[Vector2D] = None,
        velocity: Optional[Vector2D] = None,
        stats: Optional[EnemyStats] = None,
        patrol_nodes: Optional[List[EnemyPatrolNode]] = None,
        boss_phases: Optional[List[BossPhase]] = None,
        current_boss_phase: int = 1,
        last_attack_time: float = 0.0,
        is_active: bool = True,
        facing_right: bool = True,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.enemy_type: str = enemy_type
        self.ai_state: str = ai_state
        self.position: Vector2D = position if position else Vector2D(300.0, 300.0)
        self.velocity: Vector2D = velocity if velocity else Vector2D(0.0, 0.0)
        self.stats: EnemyStats = stats if stats else EnemyStats()
        self.patrol_nodes: List[EnemyPatrolNode] = patrol_nodes if patrol_nodes is not None else []
        self.boss_phases: List[BossPhase] = boss_phases if boss_phases is not None else []
        self.current_boss_phase: int = int(current_boss_phase)
        self.last_attack_time: float = float(last_attack_time)
        self.is_active: bool = bool(is_active)
        self.facing_right: bool = bool(facing_right)

    def take_damage(self, amount: int) -> bool:
        """Inflict damage on enemy. Return True if enemy dies."""
        effective_damage = max(1, amount - self.stats.defense)
        self.stats.health = max(0, self.stats.health - effective_damage)
        self.ai_state = EnemyAIState.HURT.value
        self.update_timestamp()
        if self.stats.health == 0:
            self.ai_state = EnemyAIState.DEAD.value
            self.is_active = False
            return True
        return False

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "enemy_type": self.enemy_type,
            "ai_state": self.ai_state,
            "position": self.position.to_dict(),
            "velocity": self.velocity.to_dict(),
            "stats": self.stats.to_dict(),
            "patrol_nodes": [node.to_dict() for node in self.patrol_nodes],
            "boss_phases": [phase.to_dict() for phase in self.boss_phases],
            "current_boss_phase": self.current_boss_phase,
            "last_attack_time": self.last_attack_time,
            "is_active": self.is_active,
            "facing_right": self.facing_right,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnemyState":
        if not isinstance(data, dict):
            raise ValueError("EnemyState.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Goblin Scout"),
            enemy_type=data.get("enemy_type", EnemyType.BASIC.value),
            ai_state=data.get("ai_state", EnemyAIState.IDLE.value),
            position=Vector2D.from_dict(data.get("position", {})),
            velocity=Vector2D.from_dict(data.get("velocity", {})),
            stats=EnemyStats.from_dict(data.get("stats", {})),
            patrol_nodes=[EnemyPatrolNode.from_dict(n) for n in data.get("patrol_nodes", [])],
            boss_phases=[BossPhase.from_dict(p) for p in data.get("boss_phases", [])],
            current_boss_phase=data.get("current_boss_phase", 1),
            last_attack_time=data.get("last_attack_time", 0.0),
            is_active=data.get("is_active", True),
            facing_right=data.get("facing_right", True),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
