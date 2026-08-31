"""
Unit tests for Save/Load System.
"""

from game.world.save_manager import SaveManager
from models.player import PlayerState


def test_save_and_load(tmp_path):
    """Test saving player state to slot and restoring."""
    manager = SaveManager()
    manager.repository.storage_directory = tmp_path

    player = PlayerState(name="Hero Saved", level=5)
    saved_file = manager.create_save("proj-test", 1, player)
    assert saved_file is not None

    loaded = manager.load_save("proj-test", 1)
    assert loaded is not None
    assert loaded.player_state.level == 5
