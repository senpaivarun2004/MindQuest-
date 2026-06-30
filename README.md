# <p align="center"><samp>MindQuest 🧠</samp></p>

<p align="center">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge" alt="License" />
</p>

<p align="center">
  <strong>An interactive HackerRank/LeetCode-style assessment and learning platform.</strong><br />
  Practice coding, theory, aptitude, and general knowledge with an advanced grading, tracking, and dashboard system.
</p>

---

## 🌟 Key Features

<table>
  <tr>
    <td width="50%">
      <h3>🎯 4 Specialized Domains</h3>
      <ul>
        <li>💻 <strong>Programming</strong> — Algorithm challenges and hands-on coding.</li>
        <li>📚 <strong>Computer Theory</strong> — Database, Operating Systems, Networking.</li>
        <li>🧠 <strong>Aptitude</strong> — Quantitative & logical reasoning problems.</li>
        <li>🌍 <strong>General Knowledge</strong> — Broad facts and trivia.</li>
      </ul>
    </td>
    <td width="50%">
      <h3>📈 Advanced Gamification</h3>
      <ul>
        <li>⚡ <strong>Difficulty Modes</strong> — Easy, Medium, and Hard challenges.</li>
        <li>💡 <strong>Intelligent Hint System</strong> — Progressive clues (costs 25% points).</li>
        <li>🏆 <strong>Global Leaderboard</strong> — Compete with peers for top ranking.</li>
        <li>📊 <strong>Interactive Dashboard</strong> — Visual stats and performance tracking.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>📂 Exportable Reports</h3>
      <ul>
        <li>📥 Export attempts and scores directly to <strong>CSV</strong>.</li>
        <li>📄 Generate beautiful, formatted printable <strong>HTML reports</strong>.</li>
      </ul>
    </td>
    <td width="50%">
      <h3>🎨 Premium Design</h3>
      <ul>
        <li>🌙 <strong>Glassmorphic UI</strong> — Dark mode tailored for programmers.</li>
        <li>✨ <strong>Micro-interactions</strong> — Fluid hover effects and transitions.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🛠️ Tech Stack & Architecture

- **Backend:** Flask (Python), SQLite (SQL database)
- **Frontend:** HTML5, CSS3 (Vanilla Glassmorphism), JavaScript (Vanilla ES6)
- **Security:** Password hashing (Werkzeug), CSRF protection, Content Security Policy (CSP) headers, and frame ancestry prevention.
- **Reporting:** Dynamic CSV parser & HTML report engine.

---

## 📊 Question Matrix

| Domain | 🟢 Easy | 🟡 Medium | 🔴 Hard | 📚 Total |
| :--- | :---: | :---: | :---: | :---: |
| **Programming** | 17 | 18 | 12 | **47** |
| **Theory** | 11 | 11 | 11 | **33** |
| **Aptitude** | 8 | 8 | 7 | **23** |
| **GK** | 6 | 6 | 6 | **18** |
| 📈 **Overall Total** | **42** | **43** | **36** | **121 Questions** |

---

## 🚀 Quick Start Guide

### 1. Clone the repository and navigate to the code directory
```bash
git clone https://github.com/your-username/MindQuest.git
cd MindQuest/Code
```

### 2. Set Up a Virtual Environment
```bash
# Create environment
python -m venv venv

# Activate environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (CMD):
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database & Seed Questions
```bash
python seed_questions.py
```

### 5. Launch the Application
```bash
python app.py
```
Open **[http://127.0.0.1:5000](http://127.0.0.1:5000)** in your web browser.

---

## 📂 Project Structure

```
MindQuest/
│
└── Code/
    ├── app.py              # Main Flask application & routes
    ├── config.py           # Configuration settings & key generation
    ├── database.py         # Database schema & connection handlers
    ├── auth.py             # User authorization flow (login, signup)
    ├── quiz.py             # Core quiz logic, scoring, and attempts
    ├── reports.py          # Export reports (CSV, HTML)
    ├── seed_questions.py   # Seeding engine with 121 pre-configured questions
    ├── learning.md         # Algorithms & study roadmap markdown resources
    ├── requirements.txt    # Application dependencies
    ├── static/
    │   ├── css/style.css   # Main stylesheet (Modern Dark Theme)
    │   └── js/main.js      # Interactive frontend client JS
    ├── templates/          # HTML templates (Layout & pages)
    │   ├── base.html       # Shared shell template
    │   ├── dashboard.html  # Main panel and stats
    │   ├── quiz.html       # Dynamic quiz screen with timer & hint drawer
    │   └── ...
    └── data/
        └── questions.db    # Auto-created SQLite database file
```

---

## ➕ Adding Custom Questions

To extend the challenge bank, edit `Code/seed_questions.py` and append new question objects to the `QUESTIONS` array:

```python
{
    "section": "programming",       # Options: programming, theory, aptitude, gk
    "difficulty": "easy",          # Options: easy, medium, hard
    "points": 10,
    "title": "Your Question Title",
    "description": "Question text or markdown here...",
    "options": json.dumps(["Option A", "Option B", "Option C", "Option D"]),
    "correct_answer": "Option A",
    "explanation": "Detailed explanation of the correct choice...",
    "hint": "Optional helpful tip...",
    "tags": json.dumps(["concept", "category"]),
}
```
Run `python seed_questions.py` to upsert the newly added questions without resetting user progress.

---

## 📄 License

This project is licensed under the MIT License. Feel free to use, modify, and distribute.
