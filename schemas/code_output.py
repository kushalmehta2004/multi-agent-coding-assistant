from pydantic import BaseModel, Field


class DeveloperOutput(BaseModel):
    code: str = Field(min_length=1)
    explanation: str = Field(min_length=3)
    dependencies: list[str] = Field(default_factory=list)
