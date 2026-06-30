"""Quiz blueprint."""
import json
import random
from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from database import query_db, execute_db
from auth import login_required, get_current_user

quiz_bp = Blueprint("quiz", __name__)


SECTIONS = {
    "programming": {"name": "Programming", "icon": "fas fa-code", "color": "#3b82f6"},
    "theory": {"name": "Theory", "icon": "fas fa-book", "color": "#a855f7"},
    "aptitude": {"name": "Aptitude", "icon": "fas fa-brain", "color": "#10b981"},
    "gk": {"name": "General Knowledge", "icon": "fas fa-globe", "color": "#f59e0b"},
}

DIFFICULTIES = {
    "easy": {"name": "Easy", "color": "#10b981", "time_limit": 300, "points_multiplier": 1},
    "medium": {"name": "Medium", "color": "#f59e0b", "time_limit": 240, "points_multiplier": 1.5},
    "hard": {"name": "Hard", "color": "#ef4444", "time_limit": 180, "points_multiplier": 2},
}


@quiz_bp.route("/sections")
@login_required
def sections():
    stats = {}
    for section in SECTIONS:
        total = query_db("SELECT COUNT(*) as cnt FROM questions WHERE section = ?", [section], one=True)["cnt"]
        solved = query_db(
            """SELECT COUNT(DISTINCT a.question_id) as cnt FROM attempts a
               JOIN questions q ON a.question_id = q.id
               WHERE q.section = ? AND a.user_id = ? AND a.is_correct = 1""",
            [section, session["user_id"]], one=True
        )["cnt"]
        stats[section] = {"total": total, "solved": solved}
    return render_template("sections.html", sections=SECTIONS, stats=stats)


@quiz_bp.route("/quiz/<section>", methods=["GET", "POST"])
@login_required
def start_quiz(section):
    if section not in SECTIONS:
        return redirect(url_for("quiz.sections"))

    difficulty = request.args.get("difficulty", "easy")
    if difficulty not in DIFFICULTIES:
        difficulty = "easy"

    count = min(int(request.args.get("count", 10)), 100)

    questions = query_db(
        "SELECT * FROM questions WHERE section = ? AND difficulty = ? ORDER BY RANDOM() LIMIT ?",
        [section, difficulty, count]
    )

    if not questions:
        flash(f"No questions available for {SECTIONS[section]['name']} ({difficulty}).", "warning")
        return redirect(url_for("quiz.sections"))

    session["current_quiz"] = {
        "section": section,
        "difficulty": difficulty,
        "question_ids": [q["id"] for q in questions],
        "answers": {},       # index_str -> selected_answer
        "time_spent": {},     # index_str -> seconds
        "hints_used": {},     # index_str -> bool
    }

    return redirect(url_for("quiz.question", index=0))


@quiz_bp.route("/quiz/question/<int:index>", methods=["GET", "POST"])
@login_required
def question(index):
    quiz = session.get("current_quiz")
    if not quiz:
        return redirect(url_for("quiz.sections"))

    question_ids = quiz["question_ids"]
    if index < 0 or index >= len(question_ids):
        return redirect(url_for("quiz.question", index=0))

    q = query_db("SELECT * FROM questions WHERE id = ?", [question_ids[index]], one=True)
    if not q:
        return redirect(url_for("quiz.sections"))

    options = json.loads(q["options"]) if q["options"] else []
    tags = json.loads(q["tags"]) if q["tags"] else []

    selected_answer = quiz.get("answers", {}).get(str(index))
    hint_used = quiz.get("hints_used", {}).get(str(index), False)
    time_spent = quiz.get("time_spent", {}).get(str(index), 0)

    return render_template(
        "quiz.html",
        question=q,
        options=options,
        tags=tags,
        index=index,
        total=len(question_ids),
        section_info=SECTIONS[quiz["section"]],
        difficulty_info=DIFFICULTIES[quiz["difficulty"]],
        selected_answer=selected_answer,
        hint_used=hint_used,
        time_spent=time_spent,
        answers=quiz.get("answers", {}),
    )


@quiz_bp.route("/quiz/save_answer", methods=["POST"])
@login_required
def save_answer():
    quiz = session.get("current_quiz")
    if not quiz:
        return jsonify({"error": "No active quiz"}), 400

    data = request.get_json()
    index = str(data.get("index"))
    answer = data.get("answer")
    time_taken = int(data.get("time_taken", 0))
    hint_used = bool(data.get("hint_used", False))

    if "answers" not in quiz:
        quiz["answers"] = {}
    if "time_spent" not in quiz:
        quiz["time_spent"] = {}
    if "hints_used" not in quiz:
        quiz["hints_used"] = {}

    quiz["answers"][index] = answer
    quiz["time_spent"][index] = quiz["time_spent"].get(index, 0) + time_taken
    if hint_used:
        quiz["hints_used"][index] = True

    session["current_quiz"] = quiz
    return jsonify({"status": "saved"})


@quiz_bp.route("/quiz/hint/<int:index>")
@login_required
def get_hint(index):
    quiz = session.get("current_quiz")
    if not quiz:
        return jsonify({"error": "No active quiz"}), 400

    question_ids = quiz["question_ids"]
    if index < 0 or index >= len(question_ids):
        return jsonify({"error": "Invalid index"}), 400

    q = query_db("SELECT hint FROM questions WHERE id = ?", [question_ids[index]], one=True)
    if not q or not q["hint"]:
        return jsonify({"hint": "No hint available for this question."})

    if "hints_used" not in quiz:
        quiz["hints_used"] = {}
    quiz["hints_used"][str(index)] = True
    
    session["current_quiz"] = quiz
    return jsonify({"hint": q["hint"]})


@quiz_bp.route("/quiz/submit", methods=["POST"])
@login_required
def submit_quiz():
    quiz = session.get("current_quiz")
    if not quiz:
        return redirect(url_for("quiz.sections"))

    question_ids = quiz["question_ids"]
    
    total_score = 0
    total_correct = 0
    total_time = 0
    results_data = []

    # Process all questions
    for index, q_id in enumerate(question_ids):
        q = query_db("SELECT * FROM questions WHERE id = ?", [q_id], one=True)
        if not q:
            continue
        
        idx_str = str(index)
        user_ans = quiz.get("answers", {}).get(idx_str, "")
        hint_used = quiz.get("hints_used", {}).get(idx_str, False)
        time_taken = quiz.get("time_spent", {}).get(idx_str, 0)
        total_time += time_taken

        is_correct = False
        if user_ans:
            is_correct = str(user_ans).strip().lower() == str(q["correct_answer"]).strip().lower()

        base_points = q["points"]
        multiplier = DIFFICULTIES[quiz["difficulty"]]["points_multiplier"]
        points = int(base_points * multiplier) if is_correct else 0

        if hint_used and is_correct:
            points = int(points * 0.75)

        # Insert attempt record
        execute_db(
            """INSERT INTO attempts (user_id, question_id, user_answer, is_correct, time_taken, hints_used, points_earned)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            [session["user_id"], q["id"], user_ans, is_correct, time_taken, 1 if hint_used else 0, points]
        )

        if is_correct:
            total_score += points
            total_correct += 1

        results_data.append({
            "question_id": q["id"],
            "title": q["title"],
            "description": q["description"],
            "options": json.loads(q["options"]) if q["options"] else [],
            "user_answer": user_ans,
            "correct_answer": q["correct_answer"],
            "is_correct": is_correct,
            "points": points,
            "explanation": q["explanation"],
        })

        # Update user's score in DB
        execute_db(
            "UPDATE users SET total_score = total_score + ?, problems_solved = problems_solved + ? WHERE id = ?",
            [points, 1 if is_correct else 0, session["user_id"]]
        )

    # Insert quiz session record
    execute_db(
        """INSERT INTO quiz_sessions (user_id, section, difficulty, score, total_questions, correct_answers, time_taken)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        [session["user_id"], quiz["section"], quiz["difficulty"],
         total_score, len(question_ids), total_correct, total_time]
    )

    # Store results in a temporary session location for rendering
    session["last_quiz_results"] = {
        "results": results_data,
        "score": total_score,
        "total": len(question_ids),
        "correct": total_correct,
        "section": quiz["section"],
        "difficulty": quiz["difficulty"],
    }

    # Clear current quiz
    session.pop("current_quiz", None)

    return redirect(url_for("quiz.results"))


@quiz_bp.route("/quiz/results")
@login_required
def results():
    results_data = session.get("last_quiz_results")
    if not results_data:
        return redirect(url_for("quiz.sections"))

    # Pop it so it cannot be re-rendered on page refresh
    session.pop("last_quiz_results", None)

    section_info = SECTIONS[results_data["section"]]
    difficulty_info = DIFFICULTIES[results_data["difficulty"]]

    return render_template(
        "results.html",
        results=results_data["results"],
        score=results_data["score"],
        total=results_data["total"],
        correct=results_data["correct"],
        section_info=section_info,
        difficulty_info=difficulty_info,
    )
