"""
GameForge Admin Service Module.
Service layer for administrator portal, health checks, diagnostic reports, and audit logs.
"""

from typing import Any, Dict, List
from diagnostics.health_checker import HealthChecker
from repositories.admin_repository import AdminRepository
from models.admin import SystemHealth, DiagnosticReport, AdminSettings


class AdminService:
    """Service layer for administrative functions."""

    def __init__(self) -> None:
        self.repository: AdminRepository = AdminRepository()

    def get_system_health(self) -> Dict[str, Any]:
        """Return system health status."""
        health = HealthChecker.get_system_health()
        return health.to_dict()

    def run_diagnostics(self) -> Dict[str, Any]:
        """Run full system diagnostics."""
        report = HealthChecker.run_diagnostics()
        self.repository.log_action("RUN_DIAGNOSTICS", "System diagnostics executed successfully")
        return report.to_dict()

    def get_audit_logs(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Return audit logs."""
        logs = self.repository.get_recent_audit_logs(limit)
        return [l.to_dict() for l in logs]

    def get_admin_settings(self) -> Dict[str, Any]:
        """Return admin settings."""
        return self.repository.get_admin_settings().to_dict()

    def save_admin_settings(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Save admin settings."""
        settings = AdminSettings.from_dict(payload)
        saved = self.repository.save_admin_settings(settings)
        self.repository.log_action("UPDATE_SETTINGS", "Global admin settings updated")
        return saved.to_dict()
