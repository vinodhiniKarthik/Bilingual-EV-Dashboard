"""Application configuration. Values come from the environment (.env optional)."""
from __future__ import annotations

import os
import secrets
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)
    DEBUG = os.getenv("EV_DEBUG", "0") == "1"
    HOST = os.getenv("EV_HOST", "127.0.0.1")
    PORT = int(os.getenv("EV_PORT", "5000"))
    TIME_SCALE = float(os.getenv("EV_TIME_SCALE", "30"))
    DB_PATH = str(BASE_DIR / os.getenv("EV_DB_PATH", "database/ev_dashboard.db"))
    MAX_CONTENT_LENGTH = 16 * 1024
    JSON_AS_ASCII = False
