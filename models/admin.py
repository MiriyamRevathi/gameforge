"""
GameForge Admin & System Diagnostics Models Module.
Defines AdminAuditLog, SystemHealth, DiagnosticReport, AdminSettings.
"""

from typing import Any, Dict, List, Optional
from models.base_model import BaseModel


class AdminAuditLog(BaseModel):
    """Audit log entry for administrator actions."""

    def __init__(
        self,
        action: str,
        user: str = "Admin",
        details: str = "",
        ip_address: str = "127.0.0.1",
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.action: str = action
        self.user: str = user
        self.details: str = details
        self.ip_address: str = ip_address

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "action": self.action,
            "user": self.user,
            "details": self.details,
            "ip_address": self.ip_address,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AdminAuditLog":
        if not isinstance(data, dict):
            raise ValueError("AdminAuditLog.from_dict requires a dictionary.")
        return cls(
            action=data.get("action", "SYSTEM_CHECK"),
            user=data.get("user", "Admin"),
            details=data.get("details", ""),
            ip_address=data.get("ip_address", "127.0.0.1"),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class SystemHealth:
    """Current system status summary."""

    def __init__(
        self,
        status: str = "Operational",
        cpu_usage_percent: float = 12.5,
        memory_usage_mb: float = 85.0,
        active_sessions: int = 4,
        storage_free_mb: float = 10240.0,
        total_projects: int = 3,
        error_count: int = 0
    ) -> None:
        self.status: str = status
        self.cpu_usage_percent: float = float(cpu_usage_percent)
        self.memory_usage_mb: float = float(memory_usage_mb)
        self.active_sessions: int = int(active_sessions)
        self.storage_free_mb: float = float(storage_free_mb)
        self.total_projects: int = int(total_projects)
        self.error_count: int = int(error_count)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "status": self.status,
            "cpu_usage_percent": self.cpu_usage_percent,
            "memory_usage_mb": self.memory_usage_mb,
            "active_sessions": self.active_sessions,
            "storage_free_mb": self.storage_free_mb,
            "total_projects": self.total_projects,
            "error_count": self.error_count,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SystemHealth":
        if not isinstance(data, dict):
            return cls()
        return cls(
            status=data.get("status", "Operational"),
            cpu_usage_percent=data.get("cpu_usage_percent", 12.5),
            memory_usage_mb=data.get("memory_usage_mb", 85.0),
            active_sessions=data.get("active_sessions", 4),
            storage_free_mb=data.get("storage_free_mb", 10240.0),
            total_projects=data.get("total_projects", 3),
            error_count=data.get("error_count", 0),
        )


class DiagnosticReport(BaseModel):
    """System diagnostic report generated on demand."""

    def __init__(
        self,
        health: Optional[SystemHealth] = None,
        warnings: Optional[List[str]] = None,
        errors: Optional[List[str]] = None,
        id: Optional[str] = None,
        created_at: Optional[str] = None,
        updated_at: Optional[str] = None
    ) -> None:
        super().__init__(id=id, created_at=created_at, updated_at=updated_at)
        self.health: SystemHealth = health if health else SystemHealth()
        self.warnings: List[str] = warnings if warnings is not None else []
        self.errors: List[str] = errors if errors is not None else []

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "health": self.health.to_dict(),
            "warnings": self.warnings,
            "errors": self.errors,
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DiagnosticReport":
        if not isinstance(data, dict):
            raise ValueError("DiagnosticReport.from_dict requires a dictionary.")
        return cls(
            health=SystemHealth.from_dict(data.get("health", {})),
            warnings=data.get("warnings", []),
            errors=data.get("errors", []),
            id=data.get("id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class AdminSettings:
    """Global admin options."""

    def __init__(
        self,
        maintenance_mode: bool = False,
        allow_guest_play: bool = True,
        debug_overlay_enabled: bool = True,
        max_active_sessions: int = 100,
        log_level: str = "INFO"
    ) -> None:
        self.maintenance_mode: bool = bool(maintenance_mode)
        self.allow_guest_play: bool = bool(allow_guest_play)
        self.debug_overlay_enabled: bool = bool(debug_overlay_enabled)
        self.max_active_sessions: int = int(max_active_sessions)
        self.log_level: str = log_level

    def to_dict(self) -> Dict[str, Any]:
        return {
            "maintenance_mode": self.maintenance_mode,
            "allow_guest_play": self.allow_guest_play,
            "debug_overlay_enabled": self.debug_overlay_enabled,
            "max_active_sessions": self.max_active_sessions,
            "log_level": self.log_level,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AdminSettings":
        if not isinstance(data, dict):
            return cls()
        return cls(
            maintenance_mode=data.get("maintenance_mode", False),
            allow_guest_play=data.get("allow_guest_play", True),
            debug_overlay_enabled=data.get("debug_overlay_enabled", True),
            max_active_sessions=data.get("max_active_sessions", 100),
            log_level=data.get("log_level", "INFO"),
        )
