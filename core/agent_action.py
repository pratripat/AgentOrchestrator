from pydantic import BaseModel
from typing import Any

class AgentAction(BaseModel):
    sender: str
    recipient: Any
    content: Any
    interaction_type: str