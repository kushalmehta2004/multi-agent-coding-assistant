from pydantic import BaseModel, Field

from schemas.constants import ExecutionState


class ExecutionResult(BaseModel):
    stdout: str = ""
    stderr: str = ""
    passed: int = Field(ge=0)
    failed: int = Field(ge=0)
    errors: list[str] = Field(default_factory=list)
    state: ExecutionState = ExecutionState.NOT_RUN
