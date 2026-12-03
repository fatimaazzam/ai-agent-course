GET_TICKET_DETAILS_TOOL = {
    "type": "function",
    "name": "get_ticket",
    "description": "Get ticket details by its id, use this when user ask about ticket details",
    "strict": True, # Force the Ai agent to use out schema
    "parameters": {
        "type": "object",
        "properties": {
            "ticket_id": {
                "type" : "integer",
                "description" : "Id of the requested ticket"
            }
        }
    },
    "required": ["ticket_id"],
    "additionalProperties": False # In order to add any other parameters
}