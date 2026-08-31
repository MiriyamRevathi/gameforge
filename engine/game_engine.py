"""
GameForge Main Game Engine Simulation Module.
Integrates physics, collisions, camera, entities, state machine, and event dispatcher into a unified engine.
"""

from enum import Enum
from typing import Any, Dict, Optional
from engine.camera import Camera2D
from engine.collision import CollisionSystem, SpatialHashGrid
from engine.entity_manager import EntityManager
from engine.event_dispatcher import EventDispatcher
from engine.particle_engine import ParticleEngine
from engine.physics import Physics2D
from engine.tilemap import TileMapManager
from models.level import LevelConfig
from models.player import PlayerState
from utils.logging_utils import GameLogger


class EngineState(str, Enum):
    """Game Engine runtime states."""
    STOPPED = "Stopped"
    RUNNING = "Running"
    PAUSED = "Paused"
    VICTORY = "Victory"
    GAME_OVER = "Game Over"


class GameEngine:
    """Main Game Engine runtime simulator."""

    def __init__(self, target_fps: int = 60) -> None:
        self.target_fps: int = int(target_fps)
        self.state: str = EngineState.STOPPED.value

        self.physics: Physics2D = Physics2D()
        self.entity_manager: EntityManager = EntityManager()
        self.camera: Camera2D = Camera2D()
        self.tilemap_manager: TileMapManager = TileMapManager()
        self.particle_engine: ParticleEngine = ParticleEngine()
        self.event_dispatcher: EventDispatcher = EventDispatcher()
        self.spatial_grid: SpatialHashGrid = SpatialHashGrid()

        self.current_level: Optional[LevelConfig] = None
        self.frame_count: int = 0
        self.elapsed_time: float = 0.0
        self.delta_time: float = 1.0 / self.target_fps

    def load_level(self, level: LevelConfig, player: Optional[PlayerState] = None) -> None:
        """Load a level and setup camera, tilemaps, and entities."""
        self.current_level = level
        self.tilemap_manager = TileMapManager(level.tilemap)

        # Setup Player
        if not player:
            player = PlayerState(name="Hero")
        player.movement.position = level.player_spawn.position.copy()
        self.entity_manager.set_player(player)

        # Setup Enemies from level spawn points
        self.entity_manager.clear()
        self.entity_manager.set_player(player)

        for spawn in level.enemy_spawns:
            from models.enemy import EnemyState, EnemyType
            enemy_type = EnemyType.BASIC.value
            if "Fast" in spawn.entity_name:
                enemy_type = EnemyType.FAST.value
            elif "Heavy" in spawn.entity_name:
                enemy_type = EnemyType.HEAVY.value
            elif "Ranged" in spawn.entity_name:
                enemy_type = EnemyType.RANGED.value
            elif "Boss" in spawn.entity_name:
                enemy_type = EnemyType.BOSS.value

            enemy = EnemyState(name=spawn.entity_name, enemy_type=enemy_type, position=spawn.position.copy())
            self.entity_manager.add_enemy(enemy)

        # Setup Camera Bounds
        world_w = level.tilemap.cols * level.tilemap.tile_size
        world_h = level.tilemap.rows * level.tilemap.tile_size
        self.camera.world_bounds_width = float(world_w)
        self.camera.world_bounds_height = float(world_h)

        self.state = EngineState.RUNNING.value
        self.frame_count = 0
        self.elapsed_time = 0.0
        GameLogger.info(f"Loaded level '{level.name}' into Game Engine.", category="ENGINE")

    def update(self, delta_time: float) -> None:
        """Step game engine simulation forward by delta_time."""
        if self.state != EngineState.RUNNING.value:
            return

        self.delta_time = delta_time
        self.elapsed_time += delta_time
        self.frame_count += 1

        player = self.entity_manager.player
        if not player:
            return

        # 1. Update Player Physics & Collisions
        solid_mask = self.tilemap_manager.get_solid_mask()
        tile_size = self.current_level.tilemap.tile_size if self.current_level else 32

        # Physics integration
        self.physics.integrate(player.movement, delta_time)

        # Tilemap Collision Resolution
        new_pos, new_vel, grounded = CollisionSystem.resolve_tile_collision(
            body_pos=player.movement.position,
            body_vel=player.movement.velocity,
            width=32.0,
            height=32.0,
            tilemap_data=solid_mask,
            tile_size=tile_size,
        )

        player.movement.position = new_pos
        player.movement.velocity = new_vel
        player.movement.is_grounded = grounded

        # 2. Camera tracking
        self.camera.follow(player.movement.position, delta_time)

        # 3. Particle engine step
        self.particle_engine.update(delta_time)

        # 4. Check Victory / Defeat conditions
        if player.health <= 0:
            self.state = EngineState.GAME_OVER.value
            self.event_dispatcher.dispatch("GAME_OVER", {"score": player.score})

    def pause(self) -> None:
        """Pause engine simulation."""
        if self.state == EngineState.RUNNING.value:
            self.state = EngineState.PAUSED.value

    def resume(self) -> None:
        """Resume engine simulation."""
        if self.state == EngineState.PAUSED.value:
            self.state = EngineState.RUNNING.value

    def restart(self) -> None:
        """Restart current level."""
        if self.current_level:
            self.load_level(self.current_level)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "state": self.state,
            "frame_count": self.frame_count,
            "elapsed_time": round(self.elapsed_time, 2),
            "target_fps": self.target_fps,
            "camera": self.camera.to_dict(),
            "entities": self.entity_manager.to_dict(),
            "particles_count": self.particle_engine.count(),
        }
