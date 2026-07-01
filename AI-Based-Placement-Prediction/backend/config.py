"""
Central configuration for the Smart Placement Portal backend.

All secrets and environment-specific values are loaded from a local .env
file (never committed to git) instead of being hardcoded in the source.
Copy .env.example to .env and adjust values for your own machine/deployment.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# --- Security ---
JWT_SECRET = os.getenv("JWT_SECRET_KEY")
if not JWT_SECRET:
    raise RuntimeError(
        "JWT_SECRET_KEY is not set. Copy backend/.env.example to backend/.env "
        "and set a unique secret (e.g. `python -c \"import secrets; print(secrets.token_hex(32))\"`)."
    )

JWT_ALGORITHM = "HS256"
JWT_EXPIRY_DAYS = 7

# --- Database ---
DB_PATH = os.getenv("DB_PATH", "placement_system.db")

# --- CORS ---
_origins = os.getenv("ALLOWED_ORIGINS", "*")
ALLOWED_ORIGINS = ["*"] if _origins.strip() == "*" else [o.strip() for o in _origins.split(",")]

# --- App identity ---
APP_NAME = os.getenv("APP_NAME", "Smart Placement Portal")
