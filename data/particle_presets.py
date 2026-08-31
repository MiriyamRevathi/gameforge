"""
GameForge Production Visual Particle FX Presets Catalog Module.
Contains datasets for 100+ Canvas visual particle FX emitter parameters.
"""

from typing import Any, Dict, List, Optional

PARTICLE_PRESETS: Dict[str, Dict[str, Any]] = {}

for i in range(1, 101):
    p_id = f"particle_preset_{i:03d}"
    fx_type = "Explosion" if i % 4 == 0 else ("Sparks" if i % 4 == 1 else ("Magic" if i % 4 == 2 else "Smoke"))
    
    PARTICLE_PRESETS[p_id] = {
        "id": p_id,
        "name": f"Particle FX #{i:03d} ({fx_type})",
        "count": 15 + (i % 30),
        "lifetime": 0.4 + (i * 0.01),
        "speed_min": 50.0,
        "speed_max": 200.0,
        "color": "#ef4444" if fx_type == "Explosion" else ("#f59e0b" if fx_type == "Sparks" else "#38bdf8"),
        "size": 3.0 + (i * 0.05),
    }


def get_particle_preset(preset_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve particle emitter preset by ID."""
    return PARTICLE_PRESETS.get(preset_id)
