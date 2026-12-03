from llm.llm_service import LlmService
from agent.agent_instructions import AGENT_INSTRUCTIONS

class AgentService:
    def __init__(self):
        self.llm_service = LlmService()

    async def run(self, message: str):
        reply = await self.llm_service.generate_With_Tools(message, AGENT_INSTRUCTIONS)
        return {
            "reply": reply,
            "message": message
        }