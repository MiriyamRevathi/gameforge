"""
GameForge 2D Physics Engine Module.
Provides rigid body dynamics, gravity integration, impulse application, and velocity damping.
"""

from typing import Any, Dict, Optional
from utils.vector import Vector2D


class PhysicsBody:
    """Rigid 2D physics body component."""

    def __init__(
        self,
        position: Optional[Any] = None,
        velocity: Optional[Any] = None,
        acceleration: Optional[Any] = None,
        mass: float = 1.0,
        friction: float = 0.85,
        gravity_scale: float = 1.0,
        max_velocity_x: float = 500.0,
        max_velocity_y: float = 1000.0,
        is_kinematic: bool = False,
        is_grounded: bool = False,
        width: float = 32.0,
        height: float = 32.0
    ) -> None:
        if isinstance(position, Vector2D):
            self.position: Vector2D = position
        elif isinstance(position, dict):
            self.position = Vector2D.from_dict(position)
        else:
            self.position = Vector2D(0.0, 0.0)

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

        self.mass: float = float(mass) if float(mass) > 0 else 1.0
        self.friction: float = float(friction)
        self.gravity_scale: float = float(gravity_scale)
        self.max_velocity_x: float = float(max_velocity_x)
        self.max_velocity_y: float = float(max_velocity_y)
        self.is_kinematic: bool = bool(is_kinematic)
        self.is_grounded: bool = bool(is_grounded)
        self.width: float = float(width)
        self.height: float = float(height)

    def apply_force(self, force: Vector2D) -> None:
        """Apply force F = m * a -> a = F / m."""
        if not self.is_kinematic:
            self.acceleration = self.acceleration.add(force.divide(self.mass))

    def apply_impulse(self, impulse: Vector2D) -> None:
        """Apply instantaneous velocity change."""
        if not self.is_kinematic:
            self.velocity = self.velocity.add(impulse.divide(self.mass))

    def clamp_velocity(self) -> None:
        """Limit velocity to maximum configured thresholds."""
        self.velocity.x = max(-self.max_velocity_x, min(self.max_velocity_x, self.velocity.x))
        self.velocity.y = max(-self.max_velocity_y, min(self.max_velocity_y, self.velocity.y))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "velocity": self.velocity.to_dict(),
            "acceleration": self.acceleration.to_dict(),
            "mass": self.mass,
            "friction": self.friction,
            "gravity_scale": self.gravity_scale,
            "max_velocity_x": self.max_velocity_x,
            "max_velocity_y": self.max_velocity_y,
            "is_kinematic": self.is_kinematic,
            "is_grounded": self.is_grounded,
            "width": self.width,
            "height": self.height,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PhysicsBody":
        if not isinstance(data, dict):
            return cls()
        return cls(
            position=data.get("position"),
            velocity=data.get("velocity"),
            acceleration=data.get("acceleration"),
            mass=data.get("mass", 1.0),
            friction=data.get("friction", 0.85),
            gravity_scale=data.get("gravity_scale", 1.0),
            max_velocity_x=data.get("max_velocity_x", 500.0),
            max_velocity_y=data.get("max_velocity_y", 1000.0),
            is_kinematic=data.get("is_kinematic", False),
            is_grounded=data.get("is_grounded", False),
            width=data.get("width", 32.0),
            height=data.get("height", 32.0),
        )


class Physics2D:
    """2D Physics simulation world step executor."""

    def __init__(self, gravity: float = 980.0) -> None:
        self.gravity: float = float(gravity)

    def integrate(self, body: PhysicsBody, delta_time: float) -> None:
        """Euler numerical integration step for physics body."""
        if body.is_kinematic or delta_time <= 0:
            return

        # Apply downward gravity force if not grounded
        if not body.is_grounded:
            gravity_force = Vector2D(0.0, self.gravity * body.gravity_scale * body.mass)
            body.apply_force(gravity_force)

        # Update velocity: v = v + a * dt
        body.velocity = body.velocity.add(body.acceleration.multiply(delta_time))

        # Apply horizontal friction when grounded
        if body.is_grounded:
            body.velocity.x *= body.friction

        body.clamp_velocity()

        # Update position: p = p + v * dt
        body.position = body.position.add(body.velocity.multiply(delta_time))

        # Reset frame acceleration
        body.acceleration.set(0.0, 0.0)
