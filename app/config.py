
import os
from dotenv import load_dotenv

load_dotenv()


# Gemini Configuration

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")


# PostgreSQL Configuration

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "sales_agent_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_SSL = os.getenv(
    "DB_SSL", "false"
).lower() == "true"


# Configuration Validation

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing")

if not GEMINI_MODEL:
    raise ValueError("GEMINI_MODEL is missing")

# Embedding Configuration

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "gemini-embedding-001"
)

EMBEDDING_DIMENSION = int(
    os.getenv("EMBEDDING_DIMENSION", "768")
)