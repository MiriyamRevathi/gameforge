"""
GameForge Production Data Catalogs & Game Databases Package.
Contains comprehensive game content datasets including items, spells, enemies, levels, quests, achievements, crafting, dialogue, audio presets, and particle FX presets.
"""

from data.item_database import ITEM_DATABASE, get_item_by_id, search_items
from data.spell_database import SPELL_DATABASE, get_spell_by_id, search_spells
from data.enemy_database import ENEMY_DATABASE, get_enemy_by_id, search_enemies
from data.level_templates import LEVEL_TEMPLATES, get_level_template
from data.dialogue_trees import DIALOGUE_TREES, get_npc_dialogue
from data.quest_database import QUEST_DATABASE, get_quest_by_id
from data.achievement_database import ACHIEVEMENT_DATABASE, get_achievement_by_id
from data.crafting_recipes import CRAFTING_RECIPES, get_recipe_by_id
from data.audio_presets import AUDIO_SYNTH_PRESETS, get_sound_preset
from data.particle_presets import PARTICLE_PRESETS, get_particle_preset

__all__ = [
    "ITEM_DATABASE",
    "get_item_by_id",
    "search_items",
    "SPELL_DATABASE",
    "get_spell_by_id",
    "search_spells",
    "ENEMY_DATABASE",
    "get_enemy_by_id",
    "search_enemies",
    "LEVEL_TEMPLATES",
    "get_level_template",
    "DIALOGUE_TREES",
    "get_npc_dialogue",
    "QUEST_DATABASE",
    "get_quest_by_id",
    "ACHIEVEMENT_DATABASE",
    "get_achievement_by_id",
    "CRAFTING_RECIPES",
    "get_recipe_by_id",
    "AUDIO_SYNTH_PRESETS",
    "get_sound_preset",
    "PARTICLE_PRESETS",
    "get_particle_preset",
]
