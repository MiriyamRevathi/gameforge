"""
Unit tests for GameForge domain models and serialization.
"""

from models.project import Project, ProjectSettings
from models.player import PlayerState, PlayerMovement
from models.enemy import EnemyState, EnemyType
from models.combat import CombatRequest, CombatResult
from models.item import Weapon, Armor
from models.level import LevelConfig, TileMap
from utils.vector import Vector2D


def test_vector2d_operations():
    """Test 2D Vector math operations."""
    v1 = Vector2D(3.0, 4.0)
    assert v1.length() == 5.0

    v2 = Vector2D(1.0, 2.0)
    v3 = v1.add(v2)
    assert v3.x == 4.0 and v3.y == 6.0

    v4 = v1.multiply(2.0)
    assert v4.x == 6.0 and v4.y == 8.0


def test_project_model_serialization():
    """Test project model to_dict and from_dict."""
    project = Project(name="Test RPG", description="Unit test project")
    data = project.to_dict()

    assert data["name"] == "Test RPG"
    assert "id" in data

    reconstructed = Project.from_dict(data)
    assert reconstructed.name == project.name
    assert reconstructed.id == project.id


def test_player_state_damage():
    """Test player state damage and leveling up."""
    player = PlayerState(name="Hero Test", health=100, max_health=100)
    died = player.take_damage(30)

    assert not died
    assert player.health < 100

    leveled = player.add_experience(150)
    assert leveled
    assert player.level == 2


def test_enemy_state():
    """Test enemy state creation and damage."""
    enemy = EnemyState(name="Goblin Test", enemy_type=EnemyType.BASIC.value)
    assert enemy.stats.health > 0

    died = enemy.take_damage(100)
    assert died
    assert enemy.stats.health == 0
    assert enemy.ai_state == "Dead"
