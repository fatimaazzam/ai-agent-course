from fastapi import APIRouter
from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated
from agent.agent_service import AgentService

router = APIRouter(prefix="/agent")

agent_service = AgentService()

class AgentRequest(BaseModel):
    message: Annotated[
        str,
    StringConstraints(min_length=1, strip_whitespace=True)]



@router.post("/chat")
async def run_agent(request: AgentRequest):
    return {
        "response" : agent_service.run(request.message)
    }
