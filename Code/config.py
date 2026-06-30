"""Application configuration."""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "hacktracker-dev-secret-key-change-in-production")
    DATABASE_PATH = os.path.join(BASE_DIR, "data", "questions.db")
    SESSION_TYPE = "filesystem"
    PERMANENT_SESSION_LIFETIME = 1800  # 30 minutes
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False  # Dev-only (set to True when HTTPS is enabled)
