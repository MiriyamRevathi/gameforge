"""
GameForge Player Models Module.
Defines PlayerState, PlayerStats, PlayerMovement, PlayerAttributes.
"""

from typing import Any, Dict, List, Optional
from models.base_model import BaseModel
from utils.vector import Vector2D


class PlayerMovement:
    """Player position, velocity, and movement state."""

    def __init__(
        self,
        position: Optional[Any] = None,
        velocity: Optional[Any] = None,
        acceleration: Optional[Any] = None,
        speed: float = 200.0,
        jump_force: float = 450.0,
        mass: float = 1.0,
        friction: float = 0.85,
        gravity_scale: float = 1.0,
        is_kinematic: bool = False,
        is_grounded: bool = False,
        is_jumping: bool = False,
        is_running: bool = False,
        facing_right: bool = True
    ) -> None:
        if isinstance(position, Vector2D):
            self.position: Vector2D = position
        elif isinstance(position, dict):
            self.position = Vector2D.from_dict(position)
        else:
            self.position = Vector2D(100.0, 300.0)

        if isinstance(velocity, Vector2D):
            self.velocity: Vector2D = velocity
        elif isinstance(velocity, dict):
            self.velocity = Vector2D.from_dict(velocity)
        else:
            self.velocity = Vector2D(0.0, 0.0)

        if isinstance(acceleration, Vector2D):
            self.acceleration: Vector2D = acceleration
        elif isinstance(acceleration, dict):
            self.acceleration = Vector2D.from_dict(acceleration)
        else:
            self.acceleration = Vector2D(0.0, 0.0)

        self.speed: float = float(speed)
        self.jump_force: float = float(jump_force)
        self.mass: float = float(mass)
        self.friction: float = float(friction)
        self.gravity_scale: float = float(gravity_scale)
        self.is_kinematic: bool = bool(is_kinematic)
        self.is_grounded: bool = bool(is_grounded)
        self.is_jumping: bool = bool(is_jumping)
        self.is_running: bool = bool(is_running)
        self.facing_right: bool = bool(facing_right)
        self.max_velocity_x: float = 500.0
        self.max_velocity_y: float = 1000.0

    def apply_force(self, force: Vector2D) -> None:
        """Apply force to player movement."""
        if not self.is_kinematic:
            self.acceleration = self.acceleration.add(force.divide(self.mass))

    def clamp_velocity(self) -> None:
        """Clamp player velocity."""
        self.velocity.x = max(-self.max_velocity_x, min(self.max_velocity_x, self.velocity.x))
        self.velocity.y = max(-self.max_velocity_y, min(self.max_velocity_y, self.velocity.y))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "velocity": self.velocity.to_dict(),
            "acceleration": self.acceleration.to_dict(),
            "speed": self.speed,
            "jump_force": self.jump_force,
            "mass": self.mass,
            "friction": self.friction,
            "gravity_scale": self.gravity_scale,
            "is_kinematic": self.is_kinematic,
            "is_grounded": self.is_grounded,
            "is_jumping": self.is_jumping,
            "is_running": self.is_running,
            "facing_right": self.facing_right,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerMovement":
        if not isinstance(data, dict):
            return cls()
        return cls(
            position=data.get("position"),
            velocity=data.get("velocity"),
            acceleration=data.get("acceleration"),
            speed=data.get("speed", 200.0),
            jump_force=data.get("jump_force", 450.0),
            mass=data.get("mass", 1.0),
            friction=data.get("friction", 0.85),
            gravity_scale=data.get("gravity_scale", 1.0),
            is_kinematic=data.get("is_kinematic", False),
            is_grounded=data.get("is_grounded", False),
            is_jumping=data.get("is_jumping", False),
            is_running=data.get("is_running", False),
            facing_right=data.get("facing_right", True),
        )


class PlayerAttributes:
    """Player core stats: strength, agility, defense, critical chance."""

    def __init__(
        self,
        strength: int = 10,
        agility: int = 10,
        defense: int = 5,
        crit_chance: float = 5.0,  # percentage
        crit_multiplier: float = 1.5
    ) -> None:
        self.strength: int = int(strength)
        self.agility: int = int(agility)
        self.defense: int = int(defense)
        self.crit_chance: float = float(crit_chance)
        self.crit_multiplier: float = float(crit_multiplier)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "strength": self.strength,
            "agility": self.agility,
            "defense": self.defense,
            "crit_chance": self.crit_chance,
            "crit_multiplier": self.crit_multiplier,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerAttributes":
        if not isinstance(data, dict):
            return cls()
        return cls(
            strength=data.get("strength", 10),
            agility=data.get("agility", 10),
            defense=data.get("defense", 5),
            crit_chance=data.get("crit_chance", 5.0),
            crit_multiplier=data.get("crit_multiplier", 1.5),
        )


class PlayerStats:
    """Lifetime player performance metrics."""

    def __init__(
        self,
        enemies_defeated: int = 0,
        bosses_defeated: int = 0,
        damage_dealt: int = 0,
        damage_taken: int = 0,
        items_collected: int = 0,
        distance_traveled: float = 0.0,
        deaths: int = 0,
        jumps_performed: int = 0
    ) -> None:
        self.enemies_defeated: int = int(enemies_defeated)
        self.bosses_defeated: int = int(bosses_defeated)
        self.damage_dealt: int = int(damage_dealt)
        self.damage_taken: int = int(damage_taken)
        self.items_collected: int = int(items_collected)
        self.distance_traveled: float = float(distance_traveled)
        self.deaths: int = int(deaths)
        self.jumps_performed: int = int(jumps_performed)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "enemies_defeated": self.enemies_defeated,
            "bosses_defeated": self.bosses_defeated,
            "damage_dealt": self.damage_dealt,
            "damage_taken": self.damage_taken,
            "items_collected": self.items_collected,
            "distance_traveled": self.distance_traveled,
            "deaths": self.deaths,
            "jumps_performed": self.jumps_performed,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerStats":
        if not isinstance(data, dict):
            return cls()
        return cls(
            enemies_defeated=data.get("enemies_defeated", 0),
            bosses_defeated=data.get("bosses_defeated", 0),
            damage_dealt=data.get("damage_dealt", 0),
            damage_taken=data.get("damage_taken", 0),
            items_collected=data.get("items_collected", 0),
            distance_traveled=data.get("distance_traveled", 0.0),
            deaths=data.get("deaths", 0),
            jumps_performed=data.get("jumps_performed", 0),
        )


class PlayerState(BaseModel):
    """Complete Player State model containing health, stamina, movement, and progression."""

    def __init__(
        self,
        name: str = "Hero",
        health: int = 100,
        max_health: int = 100,
        stamina: float = 100.0,
        max_stamina: float = 100.0,
        level: int = 1,
        experience: int = 0,
        experience_to_next_level: int = 100,
        score: int = 0,
        lives: int = 3,
        movement: Optional[PlayerMovement] = None,
        attributes: Optional[PlayerAttributes] = None,
        stats: Optional[PlayerStats] = None,
        checkpoint_id: Optional[str] = None,
        inventory_id: Optional[str] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.name: str = name
        self.health: int = int(health)
        self.max_health: int = int(max_health)
        self.stamina: float = float(stamina)
        self.max_stamina: float = float(max_stamina)
        self.level: int = int(level)
        self.experience: int = int(experience)
        self.experience_to_next_level: int = int(experience_to_next_level)
        self.score: int = int(score)
        self.lives: int = int(lives)
        self.movement: PlayerMovement = movement if movement else PlayerMovement()
        self.attributes: PlayerAttributes = attributes if attributes else PlayerAttributes()
        self.stats: PlayerStats = stats if stats else PlayerStats()
        self.checkpoint_id: Optional[str] = checkpoint_id
        self.inventory_id: Optional[str] = inventory_id

    def take_damage(self, amount: int) -> bool:
        """Apply damage to player after defense reduction. Return True if player died."""
        effective_damage = max(1, amount - self.attributes.defense)
        self.health = max(0, self.health - effective_damage)
        self.stats.damage_taken += effective_damage
        self.update_timestamp()
        if self.health == 0:
            self.on_death()
            return True
        return False

    def heal(self, amount: int) -> None:
        """Heal player by specified amount up to max health."""
        self.health = min(self.max_health, self.health + amount)
        self.update_timestamp()

    def consume_stamina(self, amount: float) -> bool:
        """Consume stamina if available. Return True if successful."""
        if self.stamina >= amount:
            self.stamina -= amount
            self.update_timestamp()
            return True
        return False

    def regen_stamina(self, delta_time: float, rate: float = 15.0) -> None:
        """Regenerate stamina over time."""
        self.stamina = min(self.max_stamina, self.stamina + rate * delta_time)

    def add_experience(self, exp: int) -> bool:
        """Add experience points and check for level up."""
        self.experience += exp
        leveled_up = False
        while self.experience >= self.experience_to_next_level:
            self.experience -= self.experience_to_next_level
            self.level += 1
            self.max_health += 20
            self.health = self.max_health
            self.attributes.strength += 2
            self.attributes.defense += 1
            self.experience_to_next_level = int(self.experience_to_next_level * 1.5)
            leveled_up = True
        self.update_timestamp()
        return leveled_up

    def add_score(self, points: int) -> None:
        """Add points to current score."""
        self.score += points
        self.update_timestamp()

    def on_death(self) -> None:
        """Handle player death lifecycle event."""
        self.lives = max(0, self.lives - 1)
        self.stats.deaths += 1
        self.health = self.max_health
        self.stamina = self.max_stamina
        self.update_timestamp()

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "name": self.name,
            "health": self.health,
            "max_health": self.max_health,
            "stamina": self.stamina,
            "max_stamina": self.max_stamina,
            "level": self.level,
            "experience": self.experience,
            "experience_to_next_level": self.experience_to_next_level,
            "score": self.score,
            "lives": self.lives,
            "movement": self.movement.to_dict(),
            "attributes": self.attributes.to_dict(),
            "stats": self.stats.to_dict(),
            "checkpoint_id": self.checkpoint_id,
            "inventory_id": self.inventory_id,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerState":
        if not isinstance(data, dict):
            raise ValueError("PlayerState.from_dict requires a dictionary.")
        return cls(
            name=data.get("name", "Hero"),
            health=data.get("health", 100),
            max_health=data.get("max_health", 100),
            stamina=data.get("stamina", 100.0),
            max_stamina=data.get("max_stamina", 100.0),
            level=data.get("level", 1),
            experience=data.get("experience", 0),
            experience_to_next_level=data.get("experience_to_next_level", 100),
            score=data.get("score", 0),
            lives=data.get("lives", 3),
            movement=PlayerMovement.from_dict(data.get("movement", {})),
            attributes=PlayerAttributes.from_dict(data.get("attributes", {})),
            stats=PlayerStats.from_dict(data.get("stats", {})),
            checkpoint_id=data.get("checkpoint_id"),
            inventory_id=data.get("inventory_id"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
