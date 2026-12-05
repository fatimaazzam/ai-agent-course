TICKET_OVERVIEW_SKILL = {
    "name" : "ticket_overview",
    "description": 'Use this when user ask about ticket',
    "instructions": """
    1- Use get_ticket to get ticket details,
    2- If user ask about employee use get_user with assigneeTo from the ticket,
    3- only return information from tools
    """
}

# In the instructions in the second point if we add just use get_user with assigneeTo from the ticket then
# Ai agent will get the user deatils even if the user did NOT ask about them, that is why we add if user ask
# about employee details