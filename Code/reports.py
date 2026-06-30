"""Reports blueprint for exporting results."""
import csv
import io
from flask import Blueprint, render_template, request, session, send_file, make_response
from database import query_db
from auth import login_required

reports_bp = Blueprint("reports", __name__)


@reports_bp.route("/reports")
@login_required
def reports_page():
    quiz_sessions = query_db(
        """SELECT * FROM quiz_sessions WHERE user_id = ? ORDER BY completed_at DESC LIMIT 20""",
        [session["user_id"]]
    )
    return render_template("reports.html", sessions=quiz_sessions)


@reports_bp.route("/reports/export/csv")
@login_required
def export_csv():
    attempts = query_db(
        """SELECT a.*, q.title, q.section, q.difficulty, q.correct_answer, q.explanation
           FROM attempts a
           JOIN questions q ON a.question_id = q.id
           WHERE a.user_id = ?
           ORDER BY a.attempted_at DESC""",
        [session["user_id"]]
    )

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Date", "Section", "Difficulty", "Question", "Your Answer", "Correct", "Points", "Time (s)"])

    for a in attempts:
        writer.writerow([
            a["attempted_at"],
            a["section"],
            a["difficulty"],
            a["title"],
            a["user_answer"],
            "Yes" if a["is_correct"] else "No",
            a["points_earned"],
            a["time_taken"],
        ])

    output.seek(0)
    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv"
    response.headers["Content-Disposition"] = "attachment; filename=quiz_report.csv"
    return response


@reports_bp.route("/reports/export/html")
@login_required
def export_html():
    user = query_db("SELECT * FROM users WHERE id = ?", [session["user_id"]], one=True)

    attempts = query_db(
        """SELECT a.*, q.title, q.section, q.difficulty, q.correct_answer, q.explanation
           FROM attempts a
           JOIN questions q ON a.question_id = q.id
           WHERE a.user_id = ?
           ORDER BY a.attempted_at DESC""",
        [session["user_id"]]
    )

    total_correct = sum(1 for a in attempts if a["is_correct"])
    total_points = sum(a["points_earned"] for a in attempts)

    html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Quiz Report - {user['username']}</title>
    <style>
        body {{ font-family: 'Segoe UI', sans-serif; background: #0b1326; color: #dae2fd; padding: 40px; }}
        h1 {{ color: #3b82f6; border-bottom: 2px solid #3b82f6; padding-bottom: 10px; }}
        .stats {{ display: flex; gap: 20px; margin: 20px 0; }}
        .stat {{ background: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.3); border-radius: 12px; padding: 20px; flex: 1; }}
        .stat h3 {{ color: #3b82f6; margin: 0 0 5px 0; font-size: 24px; }}
        .stat p {{ color: #c2c6d6; margin: 0; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th {{ background: #171f33; color: #3b82f6; padding: 12px; text-align: left; border-bottom: 2px solid #3b82f6; }}
        td {{ padding: 10px 12px; border-bottom: 1px solid rgba(255,255,255,0.1); }}
        tr:hover {{ background: rgba(59, 130, 246, 0.05); }}
        .correct {{ color: #10b981; }}
        .incorrect {{ color: #ef4444; }}
    </style>
</head>
<body>
    <h1>Quiz Report - {user['username']}</h1>
    <div class="stats">
        <div class="stat"><h3>{total_correct}</h3><p>Correct Answers</p></div>
        <div class="stat"><h3>{len(attempts)}</h3><p>Total Attempts</p></div>
        <div class="stat"><h3>{total_points}</h3><p>Total Points</p></div>
        <div class="stat"><h3>{(total_correct/len(attempts)*100) if attempts else 0:.1f}%</h3><p>Accuracy</p></div>
    </div>
    <table>
        <tr><th>Date</th><th>Section</th><th>Difficulty</th><th>Question</th><th>Your Answer</th><th>Correct</th><th>Points</th></tr>"""

    for a in attempts:
        cls = "correct" if a["is_correct"] else "incorrect"
        html += f"""
        <tr>
            <td>{a['attempted_at']}</td>
            <td>{a['section']}</td>
            <td>{a['difficulty']}</td>
            <td>{a['title']}</td>
            <td>{a['user_answer']}</td>
            <td class="{cls}">{'Yes' if a['is_correct'] else 'No'}</td>
            <td>{a['points_earned']}</td>
        </tr>"""

    html += """
    </table>
</body>
</html>"""

    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    response.headers["Content-Disposition"] = "attachment; filename=quiz_report.html"
    return response
