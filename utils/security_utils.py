"""
GameForge Security & Sanitization Utilities.
Provides string sanitization, safe filename validation, and token generation.
"""

import re
import uuid
import secrets
import html
from typing import Optional


class SecurityUtils:
    """Security helper routines to prevent path traversal and HTML injection."""

    SAFE_FILENAME_REGEX = re.compile(r"^[a-zA-Z0-9_\-]+$")
    SAFE_ID_REGEX = re.compile(r"^[a-zA-Z0-9_\-\.]+$")

    @staticmethod
    def sanitize_string(text: str, max_length: Optional[int] = None) -> str:
        """Escape HTML characters and sanitize string input."""
        if not isinstance(text, str):
            return ""
        cleaned = html.escape(text.strip())
        if max_length and len(cleaned) > max_length:
            return cleaned[:max_length]
        return cleaned

    @staticmethod
    def sanitize_filename(filename: str) -> str:
        """Sanitize a filename by removing path separators and unsafe characters."""
        if not isinstance(filename, str):
            return "unnamed_file"
        # Strip path traversal attempts
        cleaned = re.sub(r"[\\/:\*\?\"<>\|]", "", filename).strip()
        cleaned = re.sub(r"\.\.+", ".", cleaned)  # prevent parent directory escape
        if not cleaned:
            return "safe_file"
        return cleaned

    @staticmethod
    def is_safe_identifier(identifier: str) -> bool:
        """Check if an ID string contains only safe alphanumeric/dash characters."""
        if not isinstance(identifier, str) or not identifier:
            return False
        return bool(SecurityUtils.SAFE_ID_REGEX.match(identifier))

    @staticmethod
    def generate_uuid() -> str:
        """Generate a random UUID v4 string."""
        return str(uuid.uuid4())

    @staticmethod
    def generate_token(length: int = 32) -> str:
        """Generate a cryptographically secure random token string."""
        return secrets.token_hex(length // 2)

    @staticmethod
    def generate_slug(name: str) -> str:
        """Convert a title or name into a safe web slug."""
        if not isinstance(name, str):
            return "item"
        slug = name.lower().strip()
        slug = re.sub(r"[^\w\s\-]", "", slug)
        slug = re.sub(r"[\s_\-]+", "-", slug)
        return slug or "item"
