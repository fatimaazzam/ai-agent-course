import json

from openai import AsyncOpenAI
from openai.resources.skills.versions import content
from pip._internal.utils import retry

from tools.get_ticket_tool import GET_TICKET_DETAILS_TOOL
from tools.get_user_tool import GET_USER_TOOL
from openai.types.responses import ResponseInputItem
from tools.tool_registry_service import ToolRegistryService

from config import OPENAI_API_KEY, OPENAI_MODEL, GROQ_API_KEY, GROQ_API_MODEL, GROQ_API_URL

class LlmService:
    def __init__(self):
        self._client = AsyncOpenAI(api_key=GROQ_API_KEY, base_url=GROQ_API_URL)
        self._model = GROQ_API_MODEL
        self._tool_registry = ToolRegistryService()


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

    async def generate_with_tools(self,
                                  input: ResponseInputItem,
                                  instructions: str):
        return await self._client.responses.create(
            model=self._model,
            input=input,
            instructions=instructions,
            tools=self._tool_registry.get_definition(),
            tool_choice='auto',
            parallel_tool_calls=False, # In order to choose only one tool each time
            # store=False    #TODO it is commited since GROQ key is used not the open API
        )

    async def select_skill(self, message:str, skills:[]):
        instructions = f"""
        Select the most suitable skill for the user's request.
        Return only the skill name.
        if no skill is suitable return none.
    
        """

        input = f"""
         Available skills:
        {json.dumps(skills)}
        
        User request: {message}
        """
        response = await self._client.responses.create(
            model=self._model,
            input=input,
            instructions=instructions
        )
        return response.output_text.strip()

