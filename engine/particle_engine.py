"""
GameForge Particle Engine Module.
Provides particle emitters, explosions, blood bursts, and trail FX calculations.
"""

import random
from typing import Any, Dict, List, Optional
from utils.vector import Vector2D


class Particle:
    """Individual particle instance."""

    def __init__(
        self,
        position: Optional[Vector2D] = None,
        velocity: Optional[Vector2D] = None,
        color: str = "#f59e0b",
        size: float = 4.0,
        lifetime: float = 0.5,
        fade: bool = True
    ) -> None:
        self.position: Vector2D = position if position else Vector2D.zero()
        self.velocity: Vector2D = velocity if velocity else Vector2D.zero()
        self.color: str = color
        self.size: float = float(size)
        self.lifetime: float = float(lifetime)
        self.max_lifetime: float = float(lifetime)
        self.fade: bool = bool(fade)
        self.alpha: float = 1.0

    def update(self, delta_time: float) -> bool:
        """Update particle physics and lifetime. Return False when dead."""
        self.lifetime -= delta_time
        if self.lifetime <= 0:
            return False

        self.position = self.position.add(self.velocity.multiply(delta_time))
        if self.fade and self.max_lifetime > 0:
            self.alpha = max(0.0, self.lifetime / self.max_lifetime)
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "position": self.position.to_dict(),
            "velocity": self.velocity.to_dict(),
            "color": self.color,
            "size": self.size,
            "alpha": self.alpha,
            "lifetime": self.lifetime,
        }


class ParticleEmitter:
    """Configurable particle emitter."""

    def __init__(
        self,
        position: Optional[Vector2D] = None,
        burst_count: int = 20,
        color: str = "#ec4899",
        min_speed: float = 50.0,
        max_speed: float = 200.0,
        min_size: float = 2.0,
        max_size: float = 6.0,
        min_lifetime: float = 0.2,
        max_lifetime: float = 0.8
    ) -> None:
        self.position: Vector2D = position if position else Vector2D.zero()
        self.burst_count: int = int(burst_count)
        self.color: str = str(color)
        self.min_speed: float = float(min_speed)
        self.max_speed: float = float(max_speed)
        self.min_size: float = float(min_size)
        self.max_size: float = float(max_size)
        self.min_lifetime: float = float(min_lifetime)
        self.max_lifetime: float = float(max_lifetime)

    def spawn_burst(self) -> List[Particle]:
        """Spawn burst of particles."""
        particles = []
        import math
        for _ in range(self.burst_count):
            angle = random.uniform(0, math.pi * 2.0)
            speed = random.uniform(self.min_speed, self.max_speed)
            vel = Vector2D(math.cos(angle) * speed, math.sin(angle) * speed)
            size = random.uniform(self.min_size, self.max_size)
            life = random.uniform(self.min_lifetime, self.max_lifetime)
            p = Particle(
                position=self.position.copy(),
                velocity=vel,
                color=self.color,
                size=size,
                lifetime=life,
            )
            particles.append(p)
        return particles


class ParticleEngine:
    """Manages active particles in game scene."""

    def __init__(self) -> None:
        self.particles: List[Particle] = []

    def spawn_explosion(self, x: float, y: float, color: str = "#ef4444", count: int = 25) -> None:
        """Spawn explosion burst at (x, y)."""
        emitter = ParticleEmitter(position=Vector2D(x, y), burst_count=count, color=color)
        self.particles.extend(emitter.spawn_burst())

    def update(self, delta_time: float) -> None:
        """Update all active particles."""
        self.particles = [p for p in self.particles if p.update(delta_time)]

    def clear(self) -> None:
        """Clear all active particles."""
        self.particles.clear()

    def count(self) -> int:
        """Return active particle count."""
        return len(self.particles)
