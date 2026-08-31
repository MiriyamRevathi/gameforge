"""
GameForge Procedural Dungeon & Platform Generator Module.
Generates randomized 2D platformer and dungeon maps using cellular automata and platform placement algorithms.
"""

import random
from typing import List, Tuple
from models.level import TileMap, TileType


class ProceduralLevelGenerator:
    """Procedural generator for 2D platformer tilemaps."""

    def __init__(self, cols: int = 32, rows: int = 18, tile_size: int = 32) -> None:
        self.cols: int = int(cols)
        self.rows: int = int(rows)
        self.tile_size: int = int(tile_size)

    def generate_platformer_map(self, difficulty: str = "Medium") -> TileMap:
        """Generate a procedural platformer level."""
        grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]

        # Solid floor and boundary walls
        for c in range(self.cols):
            grid[self.rows - 1][c] = TileType.SOLID.value
            grid[self.rows - 2][c] = TileType.SOLID.value
            grid[0][c] = TileType.SOLID.value

        for r in range(self.rows):
            grid[r][0] = TileType.SOLID.value
            grid[r][self.cols - 1] = TileType.SOLID.value

        # Random platforms
        num_platforms = 5 if difficulty == "Easy" else 8
        for _ in range(num_platforms):
            start_col = random.randint(4, self.cols - 10)
            length = random.randint(4, 7)
            row = random.randint(5, self.rows - 5)
            for c in range(start_col, min(self.cols - 2, start_col + length)):
                grid[row][c] = TileType.PLATFORM.value

        # Exit portal on far right platform
        grid[self.rows - 3][self.cols - 2] = TileType.EXIT.value

        return TileMap(cols=self.cols, rows=self.rows, tile_size=self.tile_size, grid_data=grid)
