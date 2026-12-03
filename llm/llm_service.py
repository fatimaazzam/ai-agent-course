from openai import AsyncOpenAI
from openai.resources.skills.versions import content

from config import OPENAI_API_KEY, OPENAI_MODEL, GROQ_API_KEY, GROQ_API_MODEL, GROQ_API_URL

class LlmService:
    def __init__(self):
        self._client = AsyncOpenAI(api_key=GROQ_API_KEY, base_url=GROQ_API_URL)
        self._model = GROQ_API_MODEL


    async def generate(self, message:str, instructions:str):
        response = await self._client.responses.create(
            model=self._model,
            input=[
                {
                    "role":'user',
                    "content":message
                }
            ],
            instructions=instructions
            #store=False    #TODO it is commited since GROQ key is used not the open API
        )
        return response.output_text
