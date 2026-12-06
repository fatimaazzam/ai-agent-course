import json.encoder
import this
from unittest import result
from llm.llm_service import LlmService
from agent.agent_instructions import AGENT_INSTRUCTIONS
from tools.tool_registry_service import ToolRegistryService
from skills.ticket_overview_skill import TICKET_OVERVIEW_SKILL
from skills.skill_registry_service import SkillRegistryService

class AgentService:
    def __init__(self):
        self.llm_service = LlmService()
        self._tool_registry = ToolRegistryService()
        self._skill_registry = SkillRegistryService()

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
            skill = await self._get_skill(message)

            reply = await self.llm_service.generate_with_tools(input, self._build_instructions(skill))

            tool_call = list(
                filter(lambda item: item.type == "function_call", reply.output)
            )
            has_tool_call = bool(tool_call)

            if not has_tool_call:
                return {
                    "reply": reply.output_text,
                    "skill": skill["name"] if skill else None,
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

    async def _get_skill(self, message: str) -> dict[str, str] | None:
        skill_name = await self.llm_service.select_skill(message, self._skill_registry.get_definition())
        skill = self._skill_registry.get_skill(skill_name)
        return skill

    def _build_instructions(self, skill):
        skill_instructions = ""
        if skill:
            skill_instructions = f"""
            Selected Skill:
            Name: {skill["name"]}
            Description: {skill["description"]}
            Instructions: {skill["instructions"]}
    
            """

        return AGENT_INSTRUCTIONS + "\n" + skill_instructions