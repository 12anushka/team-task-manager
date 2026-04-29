from flask import Blueprint, request, jsonify
from models import Project, Task, User
from extensions import db   # ✅ CORRECT
from datetime import datetime

main_bp = Blueprint('main', __name__)

# Create Project (Admin only)
@main_bp.route("/projects", methods=["POST"])
def create_project():
    data = request.json

    project = Project(
        name=data["name"],
        owner_id=data["owner_id"]
    )

    db.session.add(project)
    db.session.commit()

    return jsonify({"message": "Project created"})


# Create Task
@main_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.json

    task = Task(
        title=data["title"],
        status="Pending",
        due_date=datetime.strptime(data["due_date"], "%Y-%m-%d"),
        user_id=data["user_id"],
        project_id=data["project_id"]
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created"})


# Update Task Status
@main_bp.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    task = Task.query.get(id)
    data = request.json

    task.status = data["status"]
    db.session.commit()

    return jsonify({"message": "Updated"})


# Dashboard
@main_bp.route("/dashboard/<int:user_id>")
def dashboard(user_id):
    tasks = Task.query.filter_by(user_id=user_id).all()

    result = []
    for t in tasks:
        result.append({
            "title": t.title,
            "status": t.status,
            "due_date": t.due_date.strftime("%Y-%m-%d")
        })

    return jsonify(result)