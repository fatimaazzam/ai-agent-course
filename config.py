import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_MODEL = os.getenv("GROQ_API_MODEL")
GROQ_API_URL = os.getenv("GROQ_API_URL")

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "ai_agent_course")
DB_USER = os.getenv("DB_USER", "agent_user")
DB_PASSWORD = os.getenv("DB_PASSWORD")