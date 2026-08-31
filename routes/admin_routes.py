"""
GameForge Admin Portal Routes Module.
Serves administration panel, diagnostic health triggers, system audit logs, and configuration overrides.
"""

from flask import render_template, request, redirect, url_for, jsonify
from routes import admin_bp
from services.admin_service import AdminService


@admin_bp.route("/")
def index():
    """Render Admin Portal."""
    service = AdminService()
    health = service.get_system_health()
    logs = service.get_audit_logs(limit=25)
    settings = service.get_admin_settings()
    return render_template("admin/index.html", health=health, audit_logs=logs, settings=settings)


@admin_bp.route("/diagnostics", methods=["POST"])
def run_diagnostics():
    """Run diagnostics trigger."""
    service = AdminService()
    report = service.run_diagnostics()
    return redirect(url_for("admin.index"))


@admin_bp.route("/settings", methods=["POST"])
def update_settings():
    """Update global admin settings."""
    service = AdminService()
    payload = {
        "maintenance_mode": "maintenance_mode" in request.form,
        "allow_guest_play": "allow_guest_play" in request.form,
        "debug_overlay_enabled": "debug_overlay_enabled" in request.form,
        "max_active_sessions": int(request.form.get("max_active_sessions", 100)),
        "log_level": request.form.get("log_level", "INFO"),
    }
    service.save_admin_settings(payload)
    return redirect(url_for("admin.index"))
