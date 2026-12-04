import json.encoder
from unittest import result
from tools.get_ticket_tool import get_ticket
from tools.get_user_tool import get_user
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
        max_iteration = 5
        iteration = 0

        while iteration < max_iteration:
            iteration += 1
            reply = await self.llm_service.generate_With_Tools(input, AGENT_INSTRUCTIONS)

            tool_call = list(
                filter(lambda item: item.type == "function_call", reply.output)
            )
            has_tool_call = bool(tool_call)

            if not has_tool_call:
                return {
                    "reply": reply.output_text,
                    "iteration": iteration

                }
            tool_call = tool_call[0]

            args = json.loads(tool_call.arguments)
            result = dict()

            if tool_call.name == "get_ticket":
                result = get_ticket(**args)
            elif tool_call.name == "get_user":
                result = get_user(**args)

            input.extend(reply.output)

            input.append(
                {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": json.dumps(result)
                }
            )

            
        return {
            "reply": "Max iteration reached",
            "iteration": iteration
        }