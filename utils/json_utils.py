"""
GameForge JSON Serialization Utilities.
Handles encoding/decoding of custom objects, dataclasses, vectors, enums, and dates.
"""

import json
from datetime import datetime, date
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Union, Optional
from utils.vector import Vector2D


class CustomJSONEncoder(json.JSONEncoder):
    """JSON Encoder capable of serializing Enums, Vector2D, datetimes, and custom objects."""

    def default(self, o: Any) -> Any:
        if isinstance(o, Enum):
            return o.value
        if isinstance(o, Vector2D):
            return o.to_dict()
        if isinstance(o, (datetime, date)):
            return o.isoformat()
        if isinstance(o, Path):
            return str(o)
        if hasattr(o, "to_dict") and callable(o.to_dict):
            return o.to_dict()
        if hasattr(o, "__dict__"):
            return o.__dict__
        return super().default(o)


class JSONSerializer:
    """Utility class for safe JSON file reading, writing, and formatting."""

    @staticmethod
    def dumps(data: Any, indent: int = 2) -> str:
        """Serialize data to JSON string with custom encoder."""
        return json.dumps(data, cls=CustomJSONEncoder, indent=indent, ensure_ascii=False)

    @staticmethod
    def loads(json_str: str) -> Any:
        """Parse JSON string into Python data structures."""
        if not json_str or not json_str.strip():
            return {}
        return json.loads(json_str)

    @staticmethod
    def save_file(file_path: Union[str, Path], data: Any, indent: int = 2) -> bool:
        """Atomically write data to JSON file."""
        target_path = Path(file_path)
        temp_path = target_path.with_suffix(".tmp")

        try:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            content = JSONSerializer.dumps(data, indent=indent)

            with open(temp_path, "w", encoding="utf-8") as f:
                f.write(content)

            # Atomic replace
            temp_path.replace(target_path)
            return True
        except Exception as err:
            if temp_path.exists():
                try:
                    temp_path.unlink()
                except OSError:
                    pass
            raise IOError(f"Failed to save JSON file at {file_path}: {str(err)}") from err

    @staticmethod
    def load_file(file_path: Union[str, Path], default: Optional[Any] = None) -> Any:
        """Read data from JSON file with optional default fallback."""
        target_path = Path(file_path)
        if not target_path.exists():
            return default if default is not None else {}

        try:
            with open(target_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    return default if default is not None else {}
                return json.loads(content)
        except Exception as err:
            raise ValueError(f"Failed to read JSON file at {file_path}: {str(err)}") from err

    @staticmethod
    def sanitize_dict(d: Dict[str, Any]) -> Dict[str, Any]:
        """Deep copy and convert any unparseable keys/values into JSON safe primitives."""
        sanitized = {}
        for key, value in d.items():
            str_key = str(key)
            if isinstance(value, dict):
                sanitized[str_key] = JSONSerializer.sanitize_dict(value)
            elif isinstance(value, list):
                sanitized[str_key] = [
                    JSONSerializer.sanitize_dict(item) if isinstance(item, dict) else item
                    for item in value
                ]
            elif isinstance(value, Enum):
                sanitized[str_key] = value.value
            elif isinstance(value, Vector2D):
                sanitized[str_key] = value.to_dict()
            elif isinstance(value, (datetime, date)):
                sanitized[str_key] = value.isoformat()
            else:
                sanitized[str_key] = value
        return sanitized
