"""Application settings, loaded from environment variables or a local .env file."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Local Study Assistant")
    database_path: str = os.getenv("DATABASE_PATH", "./study_assistant.db")
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    ollama_timeout_seconds: float = float(os.getenv("OLLAMA_TIMEOUT_SECONDS", "120"))
    max_input_chars: int = int(os.getenv("MAX_INPUT_CHARS", "20000"))


settings = Settings()
