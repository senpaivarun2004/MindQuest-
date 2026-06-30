"""Main Flask application."""
from flask import Flask, render_template, redirect, url_for, session
from config import Config
from database import init_db, query_db
from auth import auth_bp, login_required, get_current_user
from quiz import quiz_bp
from reports import reports_bp
from admin import admin_bp

import secrets
from flask import abort, request

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

app.register_blueprint(auth_bp)
app.register_blueprint(quiz_bp)
app.register_blueprint(reports_bp)
app.register_blueprint(admin_bp)


@app.before_request
def before_request():
    session.permanent = True
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)
    
    if request.method == "POST":
        # Accept CSRF from headers, form fields, or JSON body
        token = request.headers.get("X-CSRF-Token") or request.form.get("csrf_token")
        if not token and request.is_json:
            try:
                token = request.get_json().get("csrf_token")
            except Exception:
                pass
        
        if not token or token != session.get("csrf_token"):
            abort(400, "CSRF verification failed: Token is missing or invalid.")


@app.context_processor
def inject_global_templates_data():
    return dict(
        csrf_token=session.get("csrf_token", ""),
        current_user=get_current_user()
    )


@app.after_request
def add_security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdnjs.cloudflare.com; "
        "font-src 'self' https://fonts.gstatic.com https://cdnjs.cloudflare.com; "
        "img-src 'self' data:; "
        "frame-ancestors 'none';"
    )
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer-when-downgrade"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response


@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("auth.login"))


@app.route("/dashboard")
@login_required
def dashboard():
    user = get_current_user()
    recent_attempts = query_db(
        """SELECT a.*, q.title, q.section, q.difficulty
           FROM attempts a JOIN questions q ON a.question_id = q.id
           WHERE a.user_id = ? ORDER BY a.attempted_at DESC LIMIT 10""",
        [session["user_id"]]
    )
    section_stats = {}
    for section in ["programming", "theory", "aptitude", "gk"]:
        solved = query_db(
            """SELECT COUNT(DISTINCT a.question_id) as cnt FROM attempts a
               JOIN questions q ON a.question_id = q.id
               WHERE q.section = ? AND a.user_id = ? AND a.is_correct = 1""",
            [section, session["user_id"]], one=True
        )["cnt"]
        section_stats[section] = solved
    return render_template("dashboard.html", user=user, recent=recent_attempts, section_stats=section_stats)


@app.route("/leaderboard")
@login_required
def leaderboard():
    leaders = query_db(
        "SELECT username, total_score, problems_solved FROM users ORDER BY total_score DESC LIMIT 20"
    )
    return render_template("leaderboard.html", leaders=leaders)


@app.route("/learning")
@login_required
def learning():
    return render_template("learning.html")


@app.route("/profile")
@login_required
def profile():
    user = get_current_user()
    stats = query_db(
        """SELECT section, difficulty, COUNT(*) as cnt, SUM(is_correct) as correct
           FROM attempts a JOIN questions q ON a.question_id = q.id
           WHERE a.user_id = ? GROUP BY section, difficulty""",
        [session["user_id"]]
    )
    return render_template("profile.html", user=user, stats=stats)


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
