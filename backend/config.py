import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    """Flask application configuration."""
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "supersecretkey-that-is-longer-than-thirty-two-chars"
    )
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"sqlite:///{BASE_DIR / 'app.db'}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get(
        "JWT_SECRET_KEY",
        "jwt-secret-key-that-is-also-longer-than-thirty-two-chars"
    )
    JWT_ACCESS_TOKEN_EXPIRES = False
    JSON_SORT_KEYS = False
