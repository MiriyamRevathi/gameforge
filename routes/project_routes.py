"""
GameForge Project Management Routes Module.
Serves project creation, listing, duplicate, delete, and configuration forms.
"""

from flask import render_template, request, redirect, url_for, jsonify, flash
from routes import project_bp
from services.project_service import ProjectService
from utils.logging_utils import GameLogger


@project_bp.route("/")
def index():
    """List all game projects."""
    service = ProjectService()
    projects = service.get_all_projects()
    return render_template("projects/index.html", projects=projects)


@project_bp.route("/new", methods=["POST"])
def create_project():
    """Create a new project from form submission."""
    service = ProjectService()
    try:
        data = {
            "name": request.form.get("name", "New Project"),
            "description": request.form.get("description", ""),
            "genre": request.form.get("genre", "Action RPG"),
            "difficulty": request.form.get("difficulty", "Medium"),
        }
        project = service.create_project(data)
        return redirect(url_for("projects.edit_project", project_id=project.id))
    except Exception as err:
        GameLogger.error(f"Failed to create project: {str(err)}", category="PROJECT")
        return redirect(url_for("projects.index"))


@project_bp.route("/<project_id>/edit")
def edit_project(project_id: str):
    """Render project settings editor page."""
    service = ProjectService()
    project = service.get_project_by_id(project_id)
    if not project:
        return redirect(url_for("projects.index"))
    return render_template("projects/editor.html", project=project)


@project_bp.route("/<project_id>/update", methods=["POST"])
def update_project(project_id: str):
    """Update project configuration."""
    service = ProjectService()
    try:
        payload = {
            "name": request.form.get("name"),
            "description": request.form.get("description"),
            "genre": request.form.get("genre"),
            "difficulty": request.form.get("difficulty"),
            "fps": request.form.get("fps"),
        }
        service.update_project_config(project_id, payload)
    except Exception as err:
        GameLogger.error(f"Error updating project config: {str(err)}", category="PROJECT")
    return redirect(url_for("projects.edit_project", project_id=project_id))


@project_bp.route("/<project_id>/duplicate", methods=["POST"])
def duplicate_project(project_id: str):
    """Duplicate an existing project."""
    service = ProjectService()
    project = service.get_project_by_id(project_id)
    if project:
        new_name = f"{project.name} (Copy)"
        service.duplicate_project(project_id, new_name)
    return redirect(url_for("projects.index"))


@project_bp.route("/<project_id>/delete", methods=["POST"])
def delete_project(project_id: str):
    """Delete a project."""
    service = ProjectService()
    service.delete_project(project_id)
    return redirect(url_for("projects.index"))
