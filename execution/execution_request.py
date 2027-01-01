from pydantic import BaseModel, Field
from typing import Literal

class ExecutionRequest(BaseModel):
    command_name: Literal["run_python", "run_pytest"]
    file: str = Field(min_length=1)