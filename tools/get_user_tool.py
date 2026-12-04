from data.users import users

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

def get_user(user_id):
    for user in users:
        if user['id'] == user_id:
            return user
    return {
        "error": f"User with ID {user_id} was not found."
    }