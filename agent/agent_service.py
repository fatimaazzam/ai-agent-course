from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL

class AgentService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = OPENAI_MODEL

    def run(self, message: str):

        return {
            "reply": "running agent ..",
            "message": message
        }