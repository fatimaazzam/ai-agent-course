from llm.llm_service import LlmService

class AgentService:
    def __init__(self):
        self.llm_service = LlmService()

    async def run(self, message: str):
        reply = await self.llm_service.generate(message)
        return {
            "reply": reply,
            "message": message
        }