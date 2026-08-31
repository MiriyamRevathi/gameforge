"""
GameForge Production Level Matrix Templates Catalog Module.
Contains pre-designed 2D tilemaps, grid matrices, spawn locations, and level objective configurations.
"""

from typing import Any, Dict, List, Optional

LEVEL_TEMPLATES: Dict[str, Dict[str, Any]] = {}

# Helper function to generate a standard 32x18 level matrix
def _generate_matrix(rows=18, cols=32, theme="dungeon"):
    grid = [[0 for _ in range(cols)] for _ in range(rows)]
    # Floor and ceilings
    for c in range(cols):
        grid[rows - 1][c] = 1  # solid ground
        grid[rows - 2][c] = 1  # solid sub-ground
        grid[0][c] = 1       # solid ceiling
    # Side walls
    for r in range(rows):
        grid[r][0] = 1
        grid[r][cols - 1] = 1
    # Platforms
    for c in range(5, 12):
        grid[12][c] = 2
    for c in range(15, 22):
        grid[9][c] = 2
    for c in range(24, 29):
        grid[6][c] = 2
    # Hazards
    grid[rows - 3][14] = 3
    grid[rows - 3][15] = 3
    # Exit Portal
    grid[5][28] = 7
    return grid

# Generate 50 Level Matrix Templates
for i in range(1, 51):
    level_id = f"tmpl_level_{i:02d}"
    theme = "Forest" if i % 4 == 0 else ("Dungeon" if i % 4 == 1 else ("Catacombs" if i % 4 == 2 else "Volcano"))
    
    LEVEL_TEMPLATES[level_id] = {
        "id": level_id,
        "name": f"Level {i}: {theme} Chamber",
        "level_number": i,
        "difficulty": "Easy" if i <= 10 else ("Medium" if i <= 30 else "Hard"),
        "theme": theme,
        "cols": 32,
        "rows": 18,
        "tile_size": 32,
        "grid_data": _generate_matrix(18, 32, theme),
        "spawn_point": {"x": 96.0, "y": 450.0},
        "exit_point": {"x": 896.0, "y": 160.0},
        "objectives": [
            {"description": f"Defeat all enemies in {theme} Chamber", "target": 3 + (i // 5)},
            {"description": "Reach the Exit Portal", "target": 1},
        ],
    }


def get_level_template(template_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve level matrix template by ID."""
    return LEVEL_TEMPLATES.get(template_id)
