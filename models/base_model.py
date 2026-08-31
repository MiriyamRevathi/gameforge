"""
GameForge Base Model Module.
Defines abstract BaseModel with serialization, attribute tracking, and validation routines.
"""

from datetime import datetime
from typing import Any, Dict, Optional, Type, TypeVar
from utils.security_utils import SecurityUtils
from utils.json_utils import JSONSerializer

T = TypeVar("T", bound="BaseModel")


class BaseModel:
    """Base class for all GameForge domain models to ensure explicit attribute initialization."""

    def __init__(self, id: Optional[str] = None, created_at: Optional[str] = None, updated_at: Optional[str] = None) -> None:
        """Initialize base attributes explicitly."""
        self.id: str = id if id else SecurityUtils.generate_uuid()
        self.created_at: str = created_at if created_at else datetime.utcnow().isoformat()
        self.updated_at: str = updated_at if updated_at else datetime.utcnow().isoformat()

    def update_timestamp(self) -> None:
        """Update updated_at timestamp to current UTC ISO time."""
        self.updated_at = datetime.utcnow().isoformat()

    def to_dict(self) -> Dict[str, Any]:
        """Convert model attributes to a JSON-serializable dictionary."""
        result: Dict[str, Any] = {}
        for key, value in self.__dict__.items():
            if hasattr(value, "to_dict") and callable(value.to_dict):
                result[key] = value.to_dict()
            elif isinstance(value, list):
                result[key] = [
                    item.to_dict() if hasattr(item, "to_dict") and callable(item.to_dict) else item
                    for item in value
                ]
            elif isinstance(value, dict):
                result[key] = {
                    k: v.to_dict() if hasattr(v, "to_dict") and callable(v.to_dict) else v
                    for k, v in value.items()
                }
            else:
                result[key] = value
        return result

    @classmethod
    def from_dict(cls: Type[T], data: Dict[str, Any]) -> T:
        """Construct model instance from dictionary payload."""
        raise NotImplementedError("Subclasses of BaseModel must implement from_dict method.")

    def clone(self) -> Any:
        """Return a deep copy clone of the model instance."""
        dict_data = self.to_dict()
        return self.__class__.from_dict(dict_data)

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id='{self.id}'>"
