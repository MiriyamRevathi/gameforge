"""
GameForge TileMap Manager Module.
Handles tile lookup, tilemap rendering data preparation, and collision grid generation.
"""

from typing import Any, Dict, List, Optional, Tuple
from models.level import TileMap, TileType


class TileMapManager:
    """Manages 2D tilemaps, collision layers, and procedural modifications."""

    def __init__(self, tilemap: Optional[TileMap] = None) -> None:
        self.tilemap: TileMap = tilemap if tilemap else TileMap()

    def get_solid_mask(self) -> List[List[int]]:
        """Return binary matrix where 1 represents solid collision tiles."""
        mask = []
        for row in self.tilemap.grid_data:
            mask_row = []
            for cell in row:
                # 1 = Solid, 2 = Platform, 3 = Hazard
                if cell in (TileType.SOLID.value, TileType.PLATFORM.value, TileType.HAZARD.value):
                    mask_row.append(cell)
                else:
                    mask_row.append(0)
            mask.append(mask_row)
        return mask

    def find_tiles_of_type(self, target_type: int) -> List[Tuple[int, int]]:
        """Return list of (column, row) coordinates for specified tile type."""
        coords = []
        for r, row in enumerate(self.tilemap.grid_data):
            for c, cell in enumerate(row):
                if cell == target_type:
                    coords.append((c, r))
        return coords

    def world_to_tile_coords(self, world_x: float, world_y: float) -> Tuple[int, int]:
        """Convert world coordinates to tile grid (col, row)."""
        col = int(world_x // self.tilemap.tile_size)
        row = int(world_y // self.tilemap.tile_size)
        return col, row

    def tile_to_world_coords(self, col: int, row: int) -> Tuple[float, float]:
        """Convert tile grid (col, row) to world coordinates (x, y)."""
        x = col * self.tilemap.tile_size
        y = row * self.tilemap.tile_size
        return float(x), float(y)
