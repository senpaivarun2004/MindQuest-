"""Admin blueprint for managing the platform."""
import json
from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import query_db, execute_db
from auth import admin_required

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin")
@admin_required
def admin_dashboard():
    # Overall statistics
    total_users = query_db("SELECT COUNT(*) as cnt FROM users", one=True)["cnt"]
    total_questions = query_db("SELECT COUNT(*) as cnt FROM questions", one=True)["cnt"]
    total_attempts = query_db("SELECT COUNT(*) as cnt FROM attempts", one=True)["cnt"]
    total_sessions = query_db("SELECT COUNT(*) as cnt FROM quiz_sessions", one=True)["cnt"]
    
    # Section statistics
    section_stats = query_db(
        "SELECT section, COUNT(*) as cnt FROM questions GROUP BY section"
    )
    
    # Recent users
    recent_users = query_db(
        "SELECT id, username, email, created_at, total_score, is_admin FROM users ORDER BY created_at DESC LIMIT 20"
    )
    
    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_questions=total_questions,
        total_attempts=total_attempts,
        total_sessions=total_sessions,
        section_stats=section_stats,
        recent_users=recent_users
    )


@admin_bp.route("/admin/questions", methods=["GET", "POST"])
@admin_required
def manage_questions():
    if request.method == "POST":
        section = request.form.get("section", "").strip()
        difficulty = request.form.get("difficulty", "easy").strip()
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        options = request.form.getlist("options")
        correct_answer = request.form.get("correct_answer", "").strip()
        explanation = request.form.get("explanation", "").strip()
        hint = request.form.get("hint", "").strip()
        tags = request.form.get("tags", "").strip()
        points = int(request.form.get("points", 10))

        if not section or not title or not correct_answer:
            flash("Required fields are missing.", "error")
            return redirect(url_for("admin.manage_questions"))

        # Clean/Format options and tags
        options_list = [o.strip() for o in options if o.strip()]
        tags_list = [t.strip() for t in tags.split(",") if t.strip()]

        execute_db(
            """INSERT INTO questions (section, difficulty, title, description, options, 
                                   correct_answer, explanation, hint, tags, points)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            [section, difficulty, title, description, json.dumps(options_list), correct_answer, explanation, hint, json.dumps(tags_list), points]
        )
        flash("Question added successfully!", "success")
        return redirect(url_for("admin.manage_questions"))

    questions = query_db("SELECT * FROM questions ORDER BY created_at DESC LIMIT 100")
    return render_template("admin/questions.html", questions=questions)
