"""
Unit tests for GameForge Flask Application and Routes.
"""

import pytest
from app import create_app
from config import TestingConfig


@pytest.fixture
def client():
    """Flask test client fixture."""
    app = create_app(TestingConfig)
    with app.test_client() as client:
        yield client


def test_dashboard_route(client):
    """Test dashboard index route returns 200 OK."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"GameForge Dashboard" in response.data


def test_health_check_route(client):
    """Test JSON health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data["status"] == "healthy"


def test_projects_route(client):
    """Test project list page."""
    response = client.get("/projects/")
    assert response.status_code == 200
    assert b"Game Projects" in response.data


def test_play_engine_route(client):
    """Test engine player view."""
    response = client.get("/engine/play/proj-shadow-realm")
    assert response.status_code == 200
    assert b"Canvas Engine View" in response.data or b"Game Engine" in response.data


def test_levels_route(client):
    """Test levels overview route."""
    response = client.get("/levels/")
    assert response.status_code == 200


def test_inventory_route(client):
    """Test inventory page."""
    response = client.get("/inventory/")
    assert response.status_code == 200


def test_quests_route(client):
    """Test quests page."""
    response = client.get("/quests/")
    assert response.status_code == 200


def test_analytics_route(client):
    """Test analytics dashboard page."""
    response = client.get("/analytics/")
    assert response.status_code == 200


def test_leaderboard_route(client):
    """Test leaderboard page."""
    response = client.get("/leaderboard/")
    assert response.status_code == 200


def test_developer_route(client):
    """Test developer debug page."""
    response = client.get("/developer/")
    assert response.status_code == 200


def test_admin_route(client):
    """Test admin portal page."""
    response = client.get("/admin/")
    assert response.status_code == 200


def test_404_not_found(client):
    """Test non-existent route returns 404."""
    response = client.get("/non-existent-page-url")
    assert response.status_code == 404
