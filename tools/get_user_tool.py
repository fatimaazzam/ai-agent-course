
GET_USER_TOOL = {
    "type": "function",
    "name": "get_user",
    "description": "Get user information by user ID",
    "strict": True, # Force the Ai agent to use out schema
    "parameters": {
        "type": "object",
        "properties": {
            "user_id": {
                "type" : "integer",
                "description" : "User ID"
            }
        }
    },
    "required": ["user_id"],
    "additionalProperties": False # In order to add any other parameters
}