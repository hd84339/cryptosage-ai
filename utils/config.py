from dotenv import load_dotenv
import os

#load variable from the .env
load_dotenv()

# Read ApI Keys
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")