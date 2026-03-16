"""
config/settings.py
Central configuration loaded from .env
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Always load from the project root .env explicitly
_BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=_BASE_DIR / ".env", override=True)


class Settings:
    # ── LLM ──────────────────────────────────────
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "openrouter")

    # OpenRouter
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
    OPENROUTER_MODEL: str = os.getenv("OPENROUTER_MODEL", "openai/gpt-oss-20b:free")

    # Gemini (optional)
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL: str = "gemini-1.5-flash"

    # OpenAI (optional)
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = "gpt-4o-mini"

    # ── Flask ─────────────────────────────────────
    FLASK_ENV: str = os.getenv("FLASK_ENV", "development")
    FLASK_DEBUG: bool = os.getenv("FLASK_DEBUG", "true").lower() == "true"
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", 5000))
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key")

    # ── Streamlit ─────────────────────────────────
    API_BASE_URL: str = os.getenv("API_BASE_URL", "http://localhost:5000")

    # ── Storage ───────────────────────────────────
    UPLOAD_FOLDER: Path = _BASE_DIR / os.getenv("UPLOAD_FOLDER", "data/uploads")
    CHROMA_DB_PATH: Path = _BASE_DIR / os.getenv("CHROMA_DB_PATH", "data/chroma_db")
    PROCESSED_FOLDER: Path = _BASE_DIR / os.getenv("PROCESSED_FOLDER", "data/processed")
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", 50))
    MAX_CONTENT_LENGTH: int = MAX_UPLOAD_SIZE_MB * 1024 * 1024
    ALLOWED_EXTENSIONS: set = {"pdf", "docx", "txt", "xlsx", "pptx"}

    # ── Chunking ──────────────────────────────────
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", 1000))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", 200))

    # ── Logging ───────────────────────────────────
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/app.log")

    def __init__(self):
        for directory in [self.UPLOAD_FOLDER, self.CHROMA_DB_PATH, self.PROCESSED_FOLDER]:
            directory.mkdir(parents=True, exist_ok=True)
        Path(_BASE_DIR / "logs").mkdir(exist_ok=True)


settings = Settings()