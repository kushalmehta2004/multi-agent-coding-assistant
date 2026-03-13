from pydantic import BaseModel, Field, field_validator


class ArchitectOutput(BaseModel):
    component_name: str = Field(min_length=1)
    design_summary: str = Field(min_length=3)
    function_signatures: list[str] = Field(default_factory=list)
    edge_cases: list[str] = Field(default_factory=list)
    dependencies: list[str] = Field(default_factory=list)

    @field_validator("function_signatures")
    @classmethod
    def ensure_at_least_one_signature(cls, value: list[str]) -> list[str]:
        if not value:
            raise ValueError("function_signatures must include at least one signature")
        return value
