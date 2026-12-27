from pydantic import BaseModel
from typing import Any

class AgentAction(BaseModel):
    tool_name: str
    params: Any
    # params: dict[str, Any]