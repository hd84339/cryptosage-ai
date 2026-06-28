from dotenv import load_dotenv, find_dotenv
from pathlib import Path
import os

project_root = Path(__file__).resolve().parents[1]

env_path = find_dotenv(usecwd=True)
if not env_path:
    env_path = project_root / ".env"

# Load environment variables from .env if available
load_dotenv(env_path)

# Read API Keys
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")