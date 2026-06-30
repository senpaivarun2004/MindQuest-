# CodeArena - Programming Practice Platform

A HackerRank/LeetCode-style web platform for practicing programming, theory, aptitude, and general knowledge questions. Built with Flask + SQLite.

## Features

- **4 Quiz Sections** — Programming (47), Theory (33), Aptitude (23), GK (18) = **121 questions**
- **3 Difficulty Levels** — Easy, Medium, Hard with time limits and point multipliers
- **Hints System** — Progressive hints, costs 25% points if used
- **Leaderboard** — Global rankings
- **Learning Resources** — Problem-solving strategies, algorithm patterns, study roadmap
- **Report Export** — Download results as CSV or HTML
- **Premium Dark Theme** — Glassmorphic UI with smooth animations

## Quick Start

### 1. Set Up Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate venv
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (CMD):
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Initialize Database & Seed Questions

```bash
python seed_questions.py
```

### 4. Run the App

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Project Structure

```
quiz_project/
├── app.py              # Main Flask application
├── config.py           # Configuration (secret key, DB path)
├── database.py         # Database models and initialization
├── auth.py             # Authentication blueprint (login/register)
├── quiz.py             # Quiz blueprint (sections, levels, attempts)
├── reports.py          # Reports blueprint (export results)
├── seed_questions.py   # Question database (121 questions)
├── learning.md         # Learning resources & guides
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore file
├── static/
│   ├── css/style.css   # Premium dark theme CSS
│   └── js/main.js      # Frontend JavaScript
├── templates/          # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── sections.html
│   ├── quiz.html
│   ├── results.html
│   ├── leaderboard.html
│   ├── learning.html
│   ├── profile.html
│   └── reports.html
└── data/
    └── questions.db    # SQLite database (auto-created)
```

## Quiz Sections

| Section | Easy | Medium | Hard | Total |
|---------|------|--------|------|-------|
| Programming | 17 | 18 | 12 | 47 |
| Theory | 11 | 11 | 11 | 33 |
| Aptitude | 8 | 8 | 7 | 23 |
| GK | 6 | 6 | 6 | 18 |
| **Total** | **42** | **43** | **36** | **121** |

## Adding More Questions

Edit `seed_questions.py` and add new question dictionaries to the `QUESTIONS` list:

```python
{
    "section": "programming",  # programming, theory, aptitude, gk
    "difficulty": "easy",       # easy, medium, hard
    "points": 10,
    "title": "Your Question Title",
    "description": "Question text here...",
    "options": json.dumps(["Option A", "Option B", "Option C", "Option D"]),
    "correct_answer": "Option A",
    "explanation": "Why this answer is correct...",
    "hint": "Helpful hint...",
    "tags": json.dumps(["tag1", "tag2"]),
}
```

Then run:
```bash
python seed_questions.py
```

The script automatically skips duplicates and adds new questions.

## Tech Stack

- **Backend:** Flask, SQLite, Werkzeug
- **Frontend:** HTML, CSS, JavaScript, Font Awesome
- **Auth:** Password hashing with Werkzeug
- **Database:** SQLite (file-based)

## License

MIT
