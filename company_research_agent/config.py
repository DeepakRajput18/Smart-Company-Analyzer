"""config.py — Smart Company Analyzer: Configuration & Environment Setup"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────────────
GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")

# ── Model Settings ────────────────────────────────────────────────────────────
GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
GROQ_TEMPERATURE: float = float(os.getenv("GROQ_TEMPERATURE", "0.2"))
GROQ_MAX_TOKENS: int = int(os.getenv("GROQ_MAX_TOKENS", "4096"))
API_TIMEOUT: int = int(os.getenv("API_TIMEOUT", "60"))

def is_groq_configured() -> bool:
    return bool(GROQ_API_KEY and GROQ_API_KEY.startswith("gsk_"))

def is_tavily_configured() -> bool:
    return bool(TAVILY_API_KEY and TAVILY_API_KEY.startswith("tvly-"))
