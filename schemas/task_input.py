from pydantic import BaseModel, Field, field_validator


class TaskInput(BaseModel):
    task: str = Field(min_length=3)
    context: str | None = None

    @field_validator("task")
    @classmethod
    def normalize_task(cls, value: str) -> str:
        normalized = value.strip()
        if len(normalized) < 3:
            raise ValueError("task must contain at least 3 non-whitespace characters")
        return normalized
