"""
GameForge 2D Camera Module.
Handles smooth camera follow, viewport clamping, zoom levels, and screen shake FX.
"""

import random
from typing import Any, Dict, Optional, Tuple
from utils.vector import Vector2D


class Camera2D:
    """2D Viewport camera tracking system."""

    def __init__(
        self,
        viewport_width: float = 1024.0,
        viewport_height: float = 576.0,
        position: Optional[Any] = None,
        zoom: float = 1.0,
        lerp_factor: float = 0.1,
        world_bounds_width: float = 2048.0,
        world_bounds_height: float = 1152.0
    ) -> None:
        self.viewport_width: float = float(viewport_width)
        self.viewport_height: float = float(viewport_height)

        if isinstance(position, Vector2D):
            self.position: Vector2D = position
        elif isinstance(position, dict):
            self.position = Vector2D.from_dict(position)
        else:
            self.position = Vector2D(0.0, 0.0)

        self.zoom: float = float(zoom)
        self.lerp_factor: float = float(lerp_factor)
        self.world_bounds_width: float = float(world_bounds_width)
        self.world_bounds_height: float = float(world_bounds_height)

        self.shake_intensity: float = 0.0
        self.shake_duration: float = 0.0
        self.offset: Vector2D = Vector2D.zero()

    def follow(self, target_position: Vector2D, delta_time: float) -> None:
        """Smoothly interpolate camera center towards target position."""
        # Calculate target camera top-left position to center target
        desired_x = target_position.x - (self.viewport_width / (2.0 * self.zoom))
        desired_y = target_position.y - (self.viewport_height / (2.0 * self.zoom))

        # Clamp desired position to world boundaries
        max_x = max(0.0, self.world_bounds_width - (self.viewport_width / self.zoom))
        max_y = max(0.0, self.world_bounds_height - (self.viewport_height / self.zoom))

        clamped_target = Vector2D(
            max(0.0, min(max_x, desired_x)),
            max(0.0, min(max_y, desired_y))
        )

        # Smooth Lerp
        alpha = min(1.0, self.lerp_factor * (delta_time * 60.0))
        self.position = self.position.lerp(clamped_target, alpha)

        # Update screen shake
        if self.shake_duration > 0:
            self.shake_duration = max(0.0, self.shake_duration - delta_time)
            self.offset.x = random.uniform(-self.shake_intensity, self.shake_intensity)
            self.offset.y = random.uniform(-self.shake_intensity, self.shake_intensity)
        else:
            self.offset.set(0.0, 0.0)

    def trigger_shake(self, intensity: float = 10.0, duration: float = 0.3) -> None:
        """Trigger screen shake effect."""
        self.shake_intensity = float(intensity)
        self.shake_duration = float(duration)

    def get_render_offset(self) -> Vector2D:
        """Get final render offset including screen shake."""
        return self.position.add(self.offset)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "viewport_width": self.viewport_width,
            "viewport_height": self.viewport_height,
            "position": self.position.to_dict(),
            "zoom": self.zoom,
            "lerp_factor": self.lerp_factor,
            "world_bounds_width": self.world_bounds_width,
            "world_bounds_height": self.world_bounds_height,
            "shake_intensity": self.shake_intensity,
            "shake_duration": self.shake_duration,
        }
