import os
from pathlib import Path
from dotenv import load_dotenv

# Locate the project root
BASE_DIR = Path(__file__).resolve().parent

# Load the project's .env file
load_dotenv(BASE_DIR / ".env")

# Shared API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")