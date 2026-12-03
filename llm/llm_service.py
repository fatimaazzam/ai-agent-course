from openai import AsyncOpenAI
from openai.resources.skills.versions import content
from tools.get_ticket_tool import GET_TICKET_DETAILS_TOOL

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

    async def generate_With_Tools(self, message: str, instructions: str):
        response = await self._client.responses.create(
            model=self._model,
            input=[
                {
                    "role": 'user',
                    "content": message
                }
            ],
            instructions=instructions,
            tools=[GET_TICKET_DETAILS_TOOL],
            tool_choice="auto"
            # store=False    #TODO it is commited since GROQ key is used not the open API
        )

        # The check for the response is needed in order to check what the agent will do next
        # LLM might return the response with a request to call get_ticket, rather than returning
        # a text answer.
        if response.status != "completed":
            raise RuntimeError(
                f"Request was not completed. Status: {response.status}"
            )

        # Extract function calls from the response.
        tool_call = list(
            map(
                lambda item: {"name": item.name, "arguments": item.arguments, "call_id": item.call_id},
                filter(lambda item: item.type == "function_call", response.output)
            )
        )
        return {
            "reply": response.output_text,
            "tool_call": tool_call,
        }