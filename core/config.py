import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
SITE_URL = os.getenv("SITE_URL", "http://127.0.0.1:5000")
FREE_LIMIT = 15