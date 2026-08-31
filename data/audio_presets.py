"""
GameForge Production Web Audio Synthesizer Presets Catalog Module.
Contains datasets for 100+ retro Web Audio API oscillator wave shapes, pitch envelopes, and gain curves.
"""

from typing import Any, Dict, List, Optional

AUDIO_SYNTH_PRESETS: Dict[str, Dict[str, Any]] = {}

for i in range(1, 101):
    s_id = f"audio_preset_{i:03d}"
    wave = "square" if i % 4 == 0 else ("sawtooth" if i % 4 == 1 else ("triangle" if i % 4 == 2 else "sine"))
    
    AUDIO_SYNTH_PRESETS[s_id] = {
        "id": s_id,
        "name": f"Sound FX #{i:03d} ({wave.capitalize()})",
        "wave_type": wave,
        "start_frequency": 150.0 + (i * 10),
        "end_frequency": 50.0 + (i * 2),
        "duration": 0.1 + (i * 0.005),
        "volume": 0.3,
        "pitch_decay": 0.08,
    }


def get_sound_preset(preset_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve audio synthesizer preset by ID."""
    return AUDIO_SYNTH_PRESETS.get(preset_id)
