from pydantic import BaseModel, Field


class TesterOutput(BaseModel):
    test_code: str = Field(min_length=1)
    test_cases_described: list[str] = Field(default_factory=list)
