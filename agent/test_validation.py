from pydantic import BaseModel, ValidationError, StringConstraints
from typing import Annotated

class AgentRequest(BaseModel):
    message: Annotated[
        str,
    StringConstraints(min_length=1, strip_whitespace=True)]

try:
    request = AgentRequest(message=" ")
    print("Valid:", repr(request.message))
except ValidationError as e:
    print("Invalid:", e)