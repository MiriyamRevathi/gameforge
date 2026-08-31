"""
GameForge Game Engine Package.
Contains 2D Physics, AABB/Raycast Collision, Spatial Hash, Camera, Particle Engine, and State Machine.
"""

from engine.physics import Physics2D, PhysicsBody
from engine.collision import CollisionSystem, AABB, SpatialHashGrid, RaycastHit
from engine.tilemap import TileMapManager
from engine.camera import Camera2D
from engine.entity_manager import EntityManager
from engine.particle_engine import ParticleEngine, ParticleEmitter
from engine.state_machine import StateMachine, State
from engine.event_dispatcher import EventDispatcher
from engine.game_engine import GameEngine, EngineState

__all__ = [
    "Physics2D",
    "PhysicsBody",
    "CollisionSystem",
    "AABB",
    "SpatialHashGrid",
    "RaycastHit",
    "TileMapManager",
    "Camera2D",
    "EntityManager",
    "ParticleEngine",
    "ParticleEmitter",
    "StateMachine",
    "State",
    "EventDispatcher",
    "GameEngine",
    "EngineState",
]
