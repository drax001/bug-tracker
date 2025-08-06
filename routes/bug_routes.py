from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app import db
from models.models import Bug, User

bug_bp = Blueprint('bug', __name__, url_prefix="/bugs")

@bug_bp.route("/")
@login_required
def list_bugs():
    bugs = Bug.query.all()
    return render_template("bugs.html", bugs=bugs)

@bug_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_bug():
    users = User.query.all()
    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        priority = request.form.get("priority")
        assigned_to = request.form.get("assigned_to")
        bug = Bug(
            title=title,
            description=description,
            priority=priority,
            created_by=current_user.id,
            assigned_to=assigned_to if assigned_to else None
        )
        db.session.add(bug)
        db.session.commit()
        flash("Bug created successfully.", "success")
        return redirect(url_for("bug.list_bugs"))
    return render_template("bug_form.html", users=users)

@bug_bp.route("/<int:bug_id>")
@login_required
def view_bug(bug_id):
    bug = Bug.query.get_or_404(bug_id)
    return render_template("view_bug.html", bug=bug)

@bug_bp.route("/<int:bug_id>/edit", methods=["GET", "POST"])
@login_required
def edit_bug(bug_id):
    bug = Bug.query.get_or_404(bug_id)
    users = User.query.all()
    if request.method == "POST":
        bug.title = request.form.get("title")
        bug.description = request.form.get("description")
        bug.priority = request.form.get("priority")
        bug.status = request.form.get("status")
        bug.assigned_to = request.form.get("assigned_to") or None
        db.session.commit()
        flash("Bug updated successfully.", "success")
        return redirect(url_for("bug.list_bugs"))
    return render_template("bug_form.html", bug=bug, users=users)

@bug_bp.route("/<int:bug_id>/delete")
@login_required
def delete_bug(bug_id):
    bug = Bug.query.get_or_404(bug_id)
    db.session.delete(bug)
    db.session.commit()
    flash("Bug deleted.", "info")
    return redirect(url_for("bug.list_bugs"))
