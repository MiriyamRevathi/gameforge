"""
GameForge Validation Utilities.
Provides strict input validation and validation error classes.
"""

import re
from typing import Any, Dict, List, Optional, Tuple, Type


class ValidationError(Exception):
    """Exception raised when payload validation fails."""

    def __init__(self, message: str, field: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message: str = message
        self.field: Optional[str] = field
        self.details: Dict[str, Any] = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Convert validation error to dict representation."""
        return {
            "error": self.message,
            "field": self.field,
            "details": self.details,
        }


class Validator:
    """Validator class for checking form inputs, request bodies, and models."""

    @staticmethod
    def validate_string(
        value: Any,
        field_name: str,
        min_length: int = 1,
        max_length: int = 255,
        required: bool = True
    ) -> str:
        """Validate string length and presence."""
        if value is None or (isinstance(value, str) and not value.strip()):
            if required:
                raise ValidationError(f"Field '{field_name}' is required.", field=field_name)
            return ""

        if not isinstance(value, str):
            raise ValidationError(f"Field '{field_name}' must be a string.", field=field_name)

        cleaned = value.strip()
        if len(cleaned) < min_length:
            raise ValidationError(
                f"Field '{field_name}' must be at least {min_length} characters.",
                field=field_name
            )
        if len(cleaned) > max_length:
            raise ValidationError(
                f"Field '{field_name}' cannot exceed {max_length} characters.",
                field=field_name
            )
        return cleaned

    @staticmethod
    def validate_int(
        value: Any,
        field_name: str,
        min_val: Optional[int] = None,
        max_val: Optional[int] = None,
        default: Optional[int] = None
    ) -> int:
        """Validate integer range and type."""
        if value is None:
            if default is not None:
                return default
            raise ValidationError(f"Field '{field_name}' is required.", field=field_name)

        try:
            val = int(value)
        except (ValueError, TypeError) as err:
            raise ValidationError(f"Field '{field_name}' must be an integer.", field=field_name) from err

        if min_val is not None and val < min_val:
            raise ValidationError(f"Field '{field_name}' must be at least {min_val}.", field=field_name)

        if max_val is not None and val > max_val:
            raise ValidationError(f"Field '{field_name}' cannot exceed {max_val}.", field=field_name)

        return val

    @staticmethod
    def validate_float(
        value: Any,
        field_name: str,
        min_val: Optional[float] = None,
        max_val: Optional[float] = None,
        default: Optional[float] = None
    ) -> float:
        """Validate float range and type."""
        if value is None:
            if default is not None:
                return default
            raise ValidationError(f"Field '{field_name}' is required.", field=field_name)

        try:
            val = float(value)
        except (ValueError, TypeError) as err:
            raise ValidationError(f"Field '{field_name}' must be a numeric value.", field=field_name) from err

        if min_val is not None and val < min_val:
            raise ValidationError(f"Field '{field_name}' must be at least {min_val}.", field=field_name)

        if max_val is not None and val > max_val:
            raise ValidationError(f"Field '{field_name}' cannot exceed {max_val}.", field=field_name)

        return val

    @staticmethod
    def validate_bool(value: Any, field_name: str, default: bool = False) -> bool:
        """Validate boolean values."""
        if value is None:
            return default
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ("true", "1", "yes", "on")
        return bool(value)

    @staticmethod
    def validate_dict(value: Any, field_name: str, required: bool = True) -> Dict[str, Any]:
        """Validate dict object."""
        if value is None:
            if required:
                raise ValidationError(f"Field '{field_name}' is required.", field=field_name)
            return {}
        if not isinstance(value, dict):
            raise ValidationError(f"Field '{field_name}' must be an object/dict.", field=field_name)
        return value

    @staticmethod
    def validate_list(value: Any, field_name: str, required: bool = True) -> List[Any]:
        """Validate list object."""
        if value is None:
            if required:
                raise ValidationError(f"Field '{field_name}' is required.", field=field_name)
            return []
        if not isinstance(value, list):
            raise ValidationError(f"Field '{field_name}' must be a list.", field=field_name)
        return value
