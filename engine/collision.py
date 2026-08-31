"""
GameForge 2D Collision Detection & Resolution Engine.
Provides Axis-Aligned Bounding Box (AABB) checks, Raycasting, Spatial Hashing, and Tile Map collisions.
"""

import math
from typing import Any, Dict, List, Optional, Tuple, Set
from utils.vector import Vector2D


class AABB:
    """Axis-Aligned Bounding Box for collision bounds."""

    def __init__(self, x: float = 0.0, y: float = 0.0, width: float = 32.0, height: float = 32.0) -> None:
        self.x: float = float(x)
        self.y: float = float(y)
        self.width: float = float(width)
        self.height: float = float(height)

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.height

    def intersects(self, other: "AABB") -> bool:
        """Check intersection with another AABB."""
        return (
            self.left < other.right and
            self.right > other.left and
            self.top < other.bottom and
            self.bottom > other.top
        )

    def contains_point(self, px: float, py: float) -> bool:
        """Check if point is inside box."""
        return self.left <= px <= self.right and self.top <= py <= self.bottom

    def to_dict(self) -> Dict[str, float]:
        return {"x": self.x, "y": self.y, "width": self.width, "height": self.height}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AABB":
        if not isinstance(data, dict):
            return cls()
        return cls(
            x=data.get("x", 0.0),
            y=data.get("y", 0.0),
            width=data.get("width", 32.0),
            height=data.get("height", 32.0),
        )


class RaycastHit:
    """Result of a 2D raycast hit test."""

    def __init__(
        self,
        hit: bool = False,
        point: Optional[Vector2D] = None,
        normal: Optional[Vector2D] = None,
        distance: float = 0.0,
        entity_id: Optional[str] = None
    ) -> None:
        self.hit: bool = bool(hit)
        self.point: Vector2D = point if point else Vector2D.zero()
        self.normal: Vector2D = normal if normal else Vector2D.zero()
        self.distance: float = float(distance)
        self.entity_id: Optional[str] = entity_id

    def to_dict(self) -> Dict[str, Any]:
        return {
            "hit": self.hit,
            "point": self.point.to_dict(),
            "normal": self.normal.to_dict(),
            "distance": self.distance,
            "entity_id": self.entity_id,
        }


class SpatialHashGrid:
    """2D Spatial Hash Grid for high-performance broad-phase collision detection."""

    def __init__(self, cell_size: int = 64) -> None:
        self.cell_size: int = int(cell_size)
        self.grid: Dict[Tuple[int, int], List[str]] = {}
        self.entity_bounds: Dict[str, AABB] = {}

    def _get_cell_coords(self, x: float, y: float) -> Tuple[int, int]:
        return (int(math.floor(x / self.cell_size)), int(math.floor(y / self.cell_size)))

    def clear(self) -> None:
        """Clear all entries from spatial grid."""
        self.grid.clear()
        self.entity_bounds.clear()

    def insert(self, entity_id: str, bounds: AABB) -> None:
        """Insert entity bounds into grid cells."""
        self.entity_bounds[entity_id] = bounds

        min_cell = self._get_cell_coords(bounds.left, bounds.top)
        max_cell = self._get_cell_coords(bounds.right, bounds.bottom)

        for cx in range(min_cell[0], max_cell[0] + 1):
            for cy in range(min_cell[1], max_cell[1] + 1):
                key = (cx, cy)
                if key not in self.grid:
                    self.grid[key] = []
                self.grid[key].append(entity_id)

    def query_potential_collisions(self, bounds: AABB) -> Set[str]:
        """Query potential colliding entity IDs in overlapping cells."""
        min_cell = self._get_cell_coords(bounds.left, bounds.top)
        max_cell = self._get_cell_coords(bounds.right, bounds.bottom)

        candidates: Set[str] = set()
        for cx in range(min_cell[0], max_cell[0] + 1):
            for cy in range(min_cell[1], max_cell[1] + 1):
                key = (cx, cy)
                if key in self.grid:
                    candidates.update(self.grid[key])
        return candidates


class CollisionSystem:
    """Narrow-phase collision detector and tile collision resolver."""

    @staticmethod
    def check_aabb_intersection(box1: AABB, box2: AABB) -> bool:
        """Narrow phase intersection check."""
        return box1.intersects(box2)

    @staticmethod
    def resolve_tile_collision(
        body_pos: Vector2D,
        body_vel: Vector2D,
        width: float,
        height: float,
        tilemap_data: List[List[int]],
        tile_size: int = 32
    ) -> Tuple[Vector2D, Vector2D, bool]:
        """Resolve entity collisions against solid tilemap tiles. Returns (new_pos, new_vel, is_grounded)."""
        new_pos = body_pos.copy()
        new_vel = body_vel.copy()
        is_grounded = False

        rows = len(tilemap_data)
        if rows == 0:
            return new_pos, new_vel, False
        cols = len(tilemap_data[0])

        # Test horizontal collision
        left_tile = int(math.floor(new_pos.x / tile_size))
        right_tile = int(math.floor((new_pos.x + width) / tile_size))
        top_tile = int(math.floor(new_pos.y / tile_size))
        bottom_tile = int(math.floor((new_pos.y + height - 1) / tile_size))

        for r in range(max(0, top_tile), min(rows, bottom_tile + 1)):
            for c in range(max(0, left_tile), min(cols, right_tile + 1)):
                if tilemap_data[r][c] == 1:  # Solid tile
                    tile_box = AABB(c * tile_size, r * tile_size, tile_size, tile_size)
                    body_box = AABB(new_pos.x, new_pos.y, width, height)
                    if body_box.intersects(tile_box):
                        if new_vel.x > 0:
                            new_pos.x = tile_box.left - width
                            new_vel.x = 0
                        elif new_vel.x < 0:
                            new_pos.x = tile_box.right
                            new_vel.x = 0

        # Test vertical collision
        left_tile = int(math.floor(new_pos.x / tile_size))
        right_tile = int(math.floor((new_pos.x + width - 1) / tile_size))
        top_tile = int(math.floor(new_pos.y / tile_size))
        bottom_tile = int(math.floor((new_pos.y + height) / tile_size))

        for r in range(max(0, top_tile), min(rows, bottom_tile + 1)):
            for c in range(max(0, left_tile), min(cols, right_tile + 1)):
                if tilemap_data[r][c] == 1 or tilemap_data[r][c] == 2:  # Solid or Platform
                    tile_box = AABB(c * tile_size, r * tile_size, tile_size, tile_size)
                    body_box = AABB(new_pos.x, new_pos.y, width, height)
                    if body_box.intersects(tile_box):
                        if new_vel.y > 0:
                            new_pos.y = tile_box.top - height
                            new_vel.y = 0
                            is_grounded = True
                        elif new_vel.y < 0 and tilemap_data[r][c] == 1:
                            new_pos.y = tile_box.bottom
                            new_vel.y = 0

        return new_pos, new_vel, is_grounded
