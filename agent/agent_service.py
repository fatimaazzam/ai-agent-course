import json.encoder
from unittest import result
from llm.llm_service import LlmService
from agent.agent_instructions import AGENT_INSTRUCTIONS
from tools.tool_registry_service import ToolRegistryService
from skills.ticket_overview_skill import TICKET_OVERVIEW_SKILL

class AgentService:
    def __init__(self):
        self.llm_service = LlmService()
        self._tool_registry = ToolRegistryService()

    async def run(self, message: str):
        input = [
            {
                "role": "user",
                "content": message
            }
        ]
        # Build agent loop
        max_iteration = 5
        iteration = 0

        while iteration < max_iteration:
            iteration += 1
            reply = await self.llm_service.generate_With_Tools(input, self._build_instructions())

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
            result = self._tool_registry.execute(tool_call.name, args)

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

    def _build_instructions(self):
        skill_instructions = f"""
        Available Skill:
        name: {TICKET_OVERVIEW_SKILL["name"]}
        Descriptions: {TICKET_OVERVIEW_SKILL["instructions"]}

        """

        return AGENT_INSTRUCTIONS + "\n" + skill_instructions