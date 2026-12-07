import json.encoder
from typing import Any, Sequence

from llm.llm_service import LlmService
from agent.agent_instructions import AGENT_INSTRUCTIONS
from tools.tool_registry_service import ToolRegistryService
from skills.ticket_overview_skill import TICKET_OVERVIEW_SKILL
from skills.skill_registry_service import SkillRegistryService
from memory.memory_service import MemoryService

# Constants
MAX_AGENT_ITERATIONS = 5
MAX_CONTEXT_ITEMS = 20

class AgentService:
    def __init__(self):
        self._llm_service = LlmService()
        self._tool_registry = ToolRegistryService()
        self._skill_registry = SkillRegistryService()
        self._memory_service = MemoryService()

    async def run(self, message: str, session_id: str):

        recent_history = await self.get_recent_history(session_id)

        user_message = {
            "role": 'user', "content": message
        }
        input = [*recent_history, user_message]

        # Only message that we need to save (avoide storing duplicate messages)
        new_message = [user_message]

        # Build agent loop
        iteration = 0
        while iteration < MAX_AGENT_ITERATIONS:
            iteration += 1

            skill, skill_instructions = await self.get_skill_instructions(message)

            reply = await self._llm_service.generate_with_tools(input, self._build_instructions(skill_instructions))

            input.extend(reply.output) # Add LLM output items to the current input list
            new_message.extend([
                item.model_dump(mode="json")
                for item in reply.output
            ])

            tool_call = list(
                filter(lambda item: item.type == "function_call", reply.output)
            )
            has_tool_call = bool(tool_call)

            if not has_tool_call:
                await self._memory_service.save_history(new_message, session_id)
                return {
                    "reply": reply.output_text,
                    "session_id": session_id,
                    "skill": skill["name"] if skill else None,
                    "iteration": iteration

                }
            tool_call = tool_call[0]

            args = json.loads(tool_call.arguments)
            result = self._tool_registry.execute(tool_call.name, args)

            tool_results = {
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": json.dumps(result)
                }

            input.append(
                tool_results
            )
            new_message.append(tool_results)


        return {
            "reply": "Max iteration reached",
            "iteration": iteration
        }

    async def get_skill_instructions(self, message: str) -> tuple[str, dict[str, str] | None]:

        skill_name = await self._llm_service.select_skill(message, self._skill_registry.get_definition())
        skill = self._skill_registry.get_skill(skill_name)
        skill_instructions = self._skill_registry.get_instructions(skill_name)
        
        return skill, skill_instructions


    async def get_recent_history(self, session_id: str) -> Sequence[Any]:

        # Retriev the previous history
        history = await self._memory_service.get_history(session_id)

        # Limit context to the last 20 history items
        last_20_messages = history[-MAX_CONTEXT_ITEMS:]

        # Avoide functions calls
        start_index = next(
            (i for i, item in enumerate(last_20_messages)
             if item.get("role") == "user"),
            len(last_20_messages)
        )

        recent_history = last_20_messages[start_index:]
        return recent_history

    def _build_instructions(self, skill_instructions):
        return AGENT_INSTRUCTIONS + "\n" + skill_instructions