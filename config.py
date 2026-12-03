import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_MODEL = os.getenv("GROQ_API_MODEL")
GROQ_API_URL = os.getenv("GROQ_API_URL")