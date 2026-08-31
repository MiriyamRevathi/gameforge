"""
GameForge Preset Repository Module.
Seeds initial sample projects, levels, items, quests, and achievements for immediate playability.
"""

from typing import List
from config import Config
from models.project import Project, ProjectSettings, Genre, Difficulty
from models.level import LevelConfig, TileMap, TileType, SpawnPoint, Checkpoint, Objective
from models.enemy import EnemyState, EnemyType, EnemyStats
from models.item import Weapon, Armor, Consumable, Collectible
from models.quest import Quest, QuestReward, ObjectiveProgress, QuestType
from models.achievement import Achievement, AchievementProgress, AchievementCategory, AchievementTrigger
from repositories.project_repository import ProjectRepository
from repositories.level_repository import LevelRepository


class PresetRepository:
    """Seeds default demo projects and content if storage is empty."""

    @staticmethod
    def seed_initial_data() -> None:
        """Check if projects exist, and seed default projects & levels if empty."""
        proj_repo = ProjectRepository()
        level_repo = LevelRepository()

        if proj_repo.count() == 0:
            PresetRepository._seed_demo_projects(proj_repo, level_repo)

    @staticmethod
    def _seed_demo_projects(proj_repo: ProjectRepository, level_repo: LevelRepository) -> None:
        """Create sample projects."""

        # 1. Level 1 Preset
        lvl1_map = TileMap(cols=32, rows=18, tile_size=32)
        # Add platforms and hazards
        for col in range(8, 14):
            lvl1_map.set_tile(col, 13, TileType.PLATFORM.value)
        for col in range(18, 24):
            lvl1_map.set_tile(col, 10, TileType.PLATFORM.value)
        lvl1_map.set_tile(15, 17, TileType.HAZARD.value)  # spike hazard
        lvl1_map.set_tile(16, 17, TileType.HAZARD.value)
        lvl1_map.set_tile(30, 16, TileType.EXIT.value)

        lvl1 = LevelConfig(
            name="Level 1: Genesis",
            level_number=1,
            difficulty="Easy",
            tilemap=lvl1_map,
            player_spawn=SpawnPoint(position={"x": 64.0, "y": 400.0}),
            enemy_spawns=[
                SpawnPoint(position={"x": 350.0, "y": 380.0}, entity_type="Enemy", entity_name="Basic Goblin"),
                SpawnPoint(position={"x": 650.0, "y": 280.0}, entity_type="Enemy", entity_name="Fast Scout"),
            ],
            objectives=[
                Objective(description="Reach the level exit portal", objective_type="Reach Exit", target_count=1),
                Objective(description="Defeat 2 enemies", objective_type="Defeat All Enemies", target_count=2),
            ],
            id="lvl-genesis-1",
        )
        level_repo.save(lvl1)

        # 2. Level 2 Preset
        lvl2_map = TileMap(cols=32, rows=18, tile_size=32)
        for col in range(5, 12):
            lvl2_map.set_tile(col, 14, TileType.PLATFORM.value)
        for col in range(16, 22):
            lvl2_map.set_tile(col, 11, TileType.PLATFORM.value)
        lvl2_map.set_tile(30, 16, TileType.EXIT.value)

        lvl2 = LevelConfig(
            name="Level 2: Dark Catacombs",
            level_number=2,
            difficulty="Medium",
            tilemap=lvl2_map,
            player_spawn=SpawnPoint(position={"x": 64.0, "y": 400.0}),
            enemy_spawns=[
                SpawnPoint(position={"x": 400.0, "y": 400.0}, entity_type="Enemy", entity_name="Heavy Guard"),
                SpawnPoint(position={"x": 580.0, "y": 300.0}, entity_type="Enemy", entity_name="Ranged Archer"),
            ],
            objectives=[
                Objective(description="Navigate to the subterranean exit", objective_type="Reach Exit", target_count=1)
            ],
            id="lvl-catacombs-2",
        )
        level_repo.save(lvl2)

        # Demo Project 1: Shadow Realm ARPG
        p1 = Project(
            name="Shadow Realm ARPG",
            description="Dark fantasy action RPG with fast platforming combat and boss encounters.",
            author="GameForge Core Team",
            version="1.0.0",
            settings=ProjectSettings(genre=Genre.ACTION_RPG.value, difficulty=Difficulty.HARD.value),
            level_ids=["lvl-genesis-1", "lvl-catacombs-2"],
            active_level_id="lvl-genesis-1",
            published=True,
            play_count=84,
            id="proj-shadow-realm",
        )
        proj_repo.save(p1)

        # Demo Project 2: Cyber Runner 2099
        p2 = Project(
            name="Cyber Runner 2099",
            description="Futuristic sci-fi platformer featuring neon hazards and high-speed traversal.",
            author="CyberDev Studios",
            version="1.2.0",
            settings=ProjectSettings(genre=Genre.PLATFORMER.value, difficulty=Difficulty.MEDIUM.value),
            level_ids=["lvl-genesis-1"],
            active_level_id="lvl-genesis-1",
            published=True,
            play_count=52,
            id="proj-cyber-runner",
        )
        proj_repo.save(p2)

        # Demo Project 3: Dungeon Quest Engine
        p3 = Project(
            name="Dungeon Quest Engine",
            description="Classic dungeon crawler engine with item loot drops and quest progression.",
            author="Retro Forge",
            version="0.9.5",
            settings=ProjectSettings(genre=Genre.DUNGEON_CRAWLER.value, difficulty=Difficulty.EASY.value),
            level_ids=["lvl-genesis-1"],
            active_level_id="lvl-genesis-1",
            published=False,
            play_count=18,
            id="proj-dungeon-quest",
        )
        proj_repo.save(p3)
