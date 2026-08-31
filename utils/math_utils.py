"""
GameForge Mathematical & Geometric Utilities.
Provides interpolation, collision formulas, distance metrics, and random number helpers.
"""

import math
import random
from typing import Tuple, List, Dict, Any, Optional


class MathUtils:
    """Collection of static mathematical helper functions for game physics & AI."""

    @staticmethod
    def clamp(value: float, min_val: float, max_val: float) -> float:
        """Clamp value between min_val and max_val."""
        return max(min_val, min(max_val, float(value)))

    @staticmethod
    def lerp(start: float, end: float, alpha: float) -> float:
        """Linearly interpolate between start and end by alpha factor (0.0 to 1.0)."""
        clamped_alpha = max(0.0, min(1.0, float(alpha)))
        return start + (end - start) * clamped_alpha

    @staticmethod
    def smoothstep(edge0: float, edge1: float, x: float) -> float:
        """Perform smooth Hermite interpolation between 0 and 1."""
        t = MathUtils.clamp((x - edge0) / (edge1 - edge0), 0.0, 1.0)
        return t * t * (3.0 - 2.0 * t)

    @staticmethod
    def map_range(
        value: float,
        in_min: float,
        in_max: float,
        out_min: float,
        out_max: float
    ) -> float:
        """Map value from input range to output range."""
        if in_max == in_min:
            return out_min
        normalized = (value - in_min) / (in_max - in_min)
        return out_min + normalized * (out_max - out_min)

    @staticmethod
    def distance_2d(x1: float, y1: float, x2: float, y2: float) -> float:
        """Calculate Euclidean distance between two 2D points."""
        dx = x2 - x1
        dy = y2 - y1
        return math.sqrt(dx * dx + dy * dy)

    @staticmethod
    def distance_squared_2d(x1: float, y1: float, x2: float, y2: float) -> float:
        """Calculate squared distance between two 2D points."""
        dx = x2 - x1
        dy = y2 - y1
        return dx * dx + dy * dy

    @staticmethod
    def angle_between_points(x1: float, y1: float, x2: float, y2: float) -> float:
        """Calculate angle in radians from (x1, y1) pointing towards (x2, y2)."""
        return math.atan2(y2 - y1, x2 - x1)

    @staticmethod
    def deg_to_rad(degrees: float) -> float:
        """Convert degrees to radians."""
        return degrees * (math.pi / 180.0)

    @staticmethod
    def rad_to_deg(radians: float) -> float:
        """Convert radians to degrees."""
        return radians * (180.0 / math.pi)

    @staticmethod
    def is_point_in_rect(
        px: float,
        py: float,
        rx: float,
        ry: float,
        rw: float,
        rh: float
    ) -> bool:
        """Check if point (px, py) is inside axis-aligned bounding box (rx, ry, rw, rh)."""
        return rx <= px <= (rx + rw) and ry <= py <= (ry + rh)

    @staticmethod
    def check_aabb_collision(
        r1x: float, r1y: float, r1w: float, r1h: float,
        r2x: float, r2y: float, r2w: float, r2h: float
    ) -> bool:
        """Axis-Aligned Bounding Box (AABB) collision test between two rectangles."""
        return (
            r1x < r2x + r2w and
            r1x + r1w > r2x and
            r1y < r2y + r2h and
            r1y + r1h > r2y
        )

    @staticmethod
    def check_circle_collision(
        c1x: float, c1y: float, r1: float,
        c2x: float, c2y: float, r2: float
    ) -> bool:
        """Check collision between two circles."""
        dist_sq = MathUtils.distance_squared_2d(c1x, c1y, c2x, c2y)
        radius_sum = r1 + r2
        return dist_sq <= (radius_sum * radius_sum)

    @staticmethod
    def check_circle_aabb_collision(
        cx: float, cy: float, cr: float,
        rx: float, ry: float, rw: float, rh: float
    ) -> bool:
        """Check collision between a circle and an AABB rectangle."""
        nearest_x = MathUtils.clamp(cx, rx, rx + rw)
        nearest_y = MathUtils.clamp(cy, ry, ry + rh)
        return MathUtils.distance_squared_2d(cx, cy, nearest_x, nearest_y) <= (cr * cr)

    @staticmethod
    def random_float(min_val: float = 0.0, max_val: float = 1.0) -> float:
        """Generate random float in range [min_val, max_val)."""
        return random.uniform(min_val, max_val)

    @staticmethod
    def random_int(min_val: int, max_val: int) -> int:
        """Generate random integer in range [min_val, max_val]."""
        return random.randint(min_val, max_val)

    @staticmethod
    def roll_chance(percent_chance: float) -> bool:
        """Roll a percentage chance (0.0 to 100.0). Return True if success."""
        clamped = MathUtils.clamp(percent_chance, 0.0, 100.0)
        return random.uniform(0.0, 100.0) <= clamped
