"""
GameForge Admin Repository Module.
Handles persistence for admin audit logs, system diagnostics, and overrides.
"""

from typing import List, Optional
from config import Config
from models.admin import AdminAuditLog, AdminSettings
from repositories.base_repository import BaseRepository
from utils.json_utils import JSONSerializer


class AdminRepository(BaseRepository[AdminAuditLog]):
    """Repository for managing Admin audit log entries."""

    def __init__(self) -> None:
        super().__init__(Config.LOGS_DIR / "audit", AdminAuditLog)
        self.settings_path = Config.LOGS_DIR / "admin_settings.json"

    def log_action(self, action: str, details: str = "", user: str = "Admin", ip: str = "127.0.0.1") -> AdminAuditLog:
        """Create and save a new audit log entry."""
        log_entry = AdminAuditLog(action=action, details=details, user=user, ip_address=ip)
        return self.save(log_entry)

    def get_recent_audit_logs(self, limit: int = 50) -> List[AdminAuditLog]:
        """Return audit logs sorted by created_at descending."""
        all_logs = self.get_all()
        return sorted(all_logs, key=lambda l: l.created_at, reverse=True)[:limit]

    def get_admin_settings(self) -> AdminSettings:
        """Load global admin settings."""
        if not self.settings_path.exists():
            default_settings = AdminSettings()
            JSONSerializer.save_file(self.settings_path, default_settings.to_dict())
            return default_settings
        try:
            data = JSONSerializer.load_file(self.settings_path)
            return AdminSettings.from_dict(data)
        except Exception:
            return AdminSettings()

    def save_admin_settings(self, settings: AdminSettings) -> AdminSettings:
        """Save global admin settings."""
        JSONSerializer.save_file(self.settings_path, settings.to_dict())
        return settings
