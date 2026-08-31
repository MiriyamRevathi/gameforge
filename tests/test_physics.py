"""
Unit tests for 2D Physics and Collision System.
"""

from engine.physics import Physics2D, PhysicsBody
from engine.collision import CollisionSystem, AABB
from utils.vector import Vector2D


def test_physics_integration():
    """Test velocity and gravity integration."""
    physics = Physics2D(gravity=980.0)
    body = PhysicsBody(position=Vector2D(0.0, 0.0), velocity=Vector2D(100.0, 0.0), is_grounded=False)

    physics.integrate(body, delta_time=0.1)

    assert body.position.x > 0.0
    assert body.velocity.y > 0.0  # gravity applied


def test_aabb_intersection():
    """Test AABB bounding box collision checks."""
    box1 = AABB(0, 0, 32, 32)
    box2 = AABB(16, 16, 32, 32)
    box3 = AABB(100, 100, 32, 32)

    assert CollisionSystem.check_aabb_intersection(box1, box2)
    assert not CollisionSystem.check_aabb_intersection(box1, box3)
