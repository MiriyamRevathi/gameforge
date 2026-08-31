"""
GameForge 2D Vector Mathematics Module.
Provides robust 2D vector operations for game engine physics and positioning.
"""

import math
from typing import Dict, Any, Union, Tuple


class Vector2D:
    """Represent a 2D mathematical vector with explicit x and y coordinates."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """Initialize Vector2D with float coordinates."""
        self.x: float = float(x)
        self.y: float = float(y)

    def copy(self) -> "Vector2D":
        """Return a copy of this vector."""
        return Vector2D(self.x, self.y)

    def set(self, x: float, y: float) -> "Vector2D":
        """Set new x and y values for this vector."""
        self.x = float(x)
        self.y = float(y)
        return self

    def add(self, other: Union["Vector2D", float]) -> "Vector2D":
        """Add another vector or scalar to this vector."""
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        return Vector2D(self.x + float(other), self.y + float(other))

    def subtract(self, other: Union["Vector2D", float]) -> "Vector2D":
        """Subtract another vector or scalar from this vector."""
        if isinstance(other, Vector2D):
            return Vector2D(self.x - other.x, self.y - other.y)
        return Vector2D(self.x - float(other), self.y - float(other))

    def multiply(self, scalar: float) -> "Vector2D":
        """Multiply this vector by a scalar."""
        return Vector2D(self.x * float(scalar), self.y * float(scalar))

    def divide(self, scalar: float) -> "Vector2D":
        """Divide this vector by a non-zero scalar."""
        val = float(scalar)
        if val == 0.0:
            raise ValueError("Cannot divide Vector2D by zero.")
        return Vector2D(self.x / val, self.y / val)

    def length(self) -> float:
        """Calculate the magnitude (length) of the vector."""
        return math.sqrt(self.x * self.x + self.y * self.y)

    def length_squared(self) -> float:
        """Calculate the squared magnitude of the vector (faster than length)."""
        return self.x * self.x + self.y * self.y

    def normalize(self) -> "Vector2D":
        """Return a unit vector in the same direction as this vector."""
        mag = self.length()
        if mag == 0.0:
            return Vector2D(0.0, 0.0)
        return Vector2D(self.x / mag, self.y / mag)

    def dot(self, other: "Vector2D") -> float:
        """Calculate the dot product with another vector."""
        return self.x * other.x + self.y * other.y

    def cross(self, other: "Vector2D") -> float:
        """Calculate the 2D cross product magnitude with another vector."""
        return self.x * other.y - self.y * other.x

    def distance_to(self, other: "Vector2D") -> float:
        """Calculate Euclidean distance to another vector."""
        dx = self.x - other.x
        dy = self.y - other.y
        return math.sqrt(dx * dx + dy * dy)

    def distance_squared_to(self, other: "Vector2D") -> float:
        """Calculate squared distance to another vector."""
        dx = self.x - other.x
        dy = self.y - other.y
        return dx * dx + dy * dy

    def angle(self) -> float:
        """Return the angle of the vector in radians relative to positive X axis."""
        return math.atan2(self.y, self.x)

    def angle_to(self, other: "Vector2D") -> float:
        """Return the angle between this vector and another vector in radians."""
        dot = self.dot(other)
        mags = self.length() * other.length()
        if mags == 0.0:
            return 0.0
        cos_angle = max(-1.0, min(1.0, dot / mags))
        return math.acos(cos_angle)

    def rotate(self, angle_radians: float) -> "Vector2D":
        """Rotate vector by a given angle in radians."""
        cos_a = math.cos(angle_radians)
        sin_a = math.sin(angle_radians)
        return Vector2D(
            self.x * cos_a - self.y * sin_a,
            self.x * sin_a + self.y * cos_a
        )

    def lerp(self, target: "Vector2D", alpha: float) -> "Vector2D":
        """Linearly interpolate towards target vector by factor alpha (0.0 to 1.0)."""
        clamped_alpha = max(0.0, min(1.0, float(alpha)))
        return Vector2D(
            self.x + (target.x - self.x) * clamped_alpha,
            self.y + (target.y - self.y) * clamped_alpha
        )

    def clamp(self, min_length: float, max_length: float) -> "Vector2D":
        """Clamp vector magnitude between min and max length."""
        mag = self.length()
        if mag == 0.0:
            return Vector2D(0.0, 0.0)
        if mag < min_length:
            return self.normalize().multiply(min_length)
        if mag > max_length:
            return self.normalize().multiply(max_length)
        return self.copy()

    def floor(self) -> "Vector2D":
        """Return vector with floored components."""
        return Vector2D(math.floor(self.x), math.floor(self.y))

    def ceil(self) -> "Vector2D":
        """Return vector with ceiled components."""
        return Vector2D(math.ceil(self.x), math.ceil(self.y))

    def round(self, decimals: int = 0) -> "Vector2D":
        """Return vector with rounded components."""
        return Vector2D(round(self.x, decimals), round(self.y, decimals))

    def to_dict(self) -> Dict[str, float]:
        """Convert vector to dictionary representation."""
        return {"x": self.x, "y": self.y}

    def to_tuple(self) -> Tuple[float, float]:
        """Convert vector to (x, y) tuple."""
        return (self.x, self.y)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Vector2D":
        """Create Vector2D instance from dictionary containing x and y keys."""
        if not isinstance(data, dict):
            return Vector2D(0.0, 0.0)
        x = float(data.get("x", 0.0))
        y = float(data.get("y", 0.0))
        return cls(x=x, y=y)

    @classmethod
    def zero(cls) -> "Vector2D":
        """Return zero vector (0, 0)."""
        return cls(0.0, 0.0)

    @classmethod
    def one(cls) -> "Vector2D":
        """Return unit vector (1, 1)."""
        return cls(1.0, 1.0)

    @classmethod
    def up(cls) -> "Vector2D":
        """Return up direction vector (0, -1)."""
        return cls(0.0, -1.0)

    @classmethod
    def down(cls) -> "Vector2D":
        """Return down direction vector (0, 1)."""
        return cls(0.0, 1.0)

    @classmethod
    def left(cls) -> "Vector2D":
        """Return left direction vector (-1, 0)."""
        return cls(-1.0, 0.0)

    @classmethod
    def right(cls) -> "Vector2D":
        """Return right direction vector (1, 0)."""
        return cls(1.0, 0.0)

    def __repr__(self) -> str:
        return f"Vector2D(x={self.x:.2f}, y={self.y:.2f})"

    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Vector2D):
            return False
        return math.isclose(self.x, other.x, abs_tol=1e-6) and math.isclose(self.y, other.y, abs_tol=1e-6)

    def __add__(self, other: Union["Vector2D", float]) -> "Vector2D":
        return self.add(other)

    def __sub__(self, other: Union["Vector2D", float]) -> "Vector2D":
        return self.subtract(other)

    def __mul__(self, scalar: float) -> "Vector2D":
        return self.multiply(scalar)

    def __truediv__(self, scalar: float) -> "Vector2D":
        return self.divide(scalar)
