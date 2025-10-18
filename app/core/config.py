import os
from dotenv import load_dotenv
from pathlib import Path

# Explicit absolute path to your .env
BASE_DIR = Path(__file__).resolve().parent.parent.parent  # points to /backend
dotenv_path = BASE_DIR / ".env"
print("DOTENVPATH", dotenv_path)
load_dotenv(dotenv_path)  # ✅ ensures Python loads the correct .env

class Settings:
    PROJECT_NAME: str = "NoobDev Platform"
    DATABASE_URL: str = os.getenv("DATABASE_URL")
    SUPABASE_URL: str = os.getenv("SUPABASE_URL")
    SUPABASE_KEY: str = os.getenv("SUPABASE_KEY")

settings = Settings()

# Debug prints to verify
print("DATABASE_URL:", settings.DATABASE_URL)
print("SUPABASE_URL:", settings.SUPABASE_URL)
print("SUPABASE_KEY:", settings.SUPABASE_KEY[:8], "...")
