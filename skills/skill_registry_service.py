from openai.types import skill

from skills.ticket_overview_skill import TICKET_OVERVIEW_SKILL
from skills.ticket_reply_skill import TICKET_REPLY_SKILL


class SkillRegistryService:
    def __init__(self):
        self._skills =[
            TICKET_OVERVIEW_SKILL,
            TICKET_REPLY_SKILL

        ]

    def get_definition(self):
        return [
            {
                "name" : skill["name"],
                "description": skill["description"]
            }
            for skill in self._skills
        ]

    def get_skill(self, name:str):
        return next(
            (skill for skill in self._skills if skill["name"] == name),
            None
        )