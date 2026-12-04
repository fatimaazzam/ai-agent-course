from tools.get_ticket_tool import GET_TICKET_DETAILS_TOOL, get_ticket
from tools.get_user_tool import GET_USER_TOOL, get_user
class ToolRegistryService:
    def __init__(self):
        self.tools = [
            {
                "definition": GET_TICKET_DETAILS_TOOL,
                "execute": lambda args: get_ticket(args["ticket_id"])
            },
            {
                "definition": GET_USER_TOOL,
                "execute": lambda args: get_user(args["user_id"])
            }
        ]

    def get_definition(self):
        return [
            tool["definition"]
            for tool in self.tools
        ]

    def execute(self, name:str, args: dict):
        # next(iterator, default)
        # generator is used in order to just find the matching tool without creating
        # another list containing all the matching tools, So the generator loop through the tools
        # one time at a time -> check the tool name it match -> stop when it finds the first match
        tool = next(
            iter([tool for tool in self.tools
             if tool["definition"]["name"] == name]),
            None
        )
        if not tool:
            raise ValueError("Tool not found")
        return tool["execute"](args)