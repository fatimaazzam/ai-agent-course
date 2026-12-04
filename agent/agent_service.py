import json.encoder
from unittest import result
from tools.get_ticket_tool import get_ticket
from llm.llm_service import LlmService
from agent.agent_instructions import AGENT_INSTRUCTIONS

class AgentService:
    def __init__(self):
        self.llm_service = LlmService()

    async def run(self, message: str):
        input = [
            {
                "role": "user",
                "content": message
            }
        ]
        reply = await self.llm_service.generate_With_Tools(input, AGENT_INSTRUCTIONS)

        tool_call = list(
            filter(lambda item: item.type == "function_call", reply.output)
        )
        has_tool_call = bool(tool_call)

        if not has_tool_call:
            return {
                "reply": reply.output_text,
                "message": message

            }
        tool_call = tool_call[0]

        args = json.loads(tool_call.arguments)
        result = get_ticket(**args)

        input.extend(reply.output)

        input.append(
            {
                "type": "function_call_output",
                "call_id": tool_call.call_id,
                "output": json.dumps(result)
            }
        )

        find_reply = await self.llm_service.generate_With_Tools(
            input,
            AGENT_INSTRUCTIONS,
            "none"
        )
        return {
            "reply": find_reply.output_text,

        }