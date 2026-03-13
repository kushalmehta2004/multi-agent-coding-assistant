from pydantic import BaseModel, Field

from schemas.constants import ReviewSeverity


class ReviewerOutput(BaseModel):
    approved: bool
    issues: list[str] = Field(default_factory=list)
    suggestions: list[str] = Field(default_factory=list)
    severity: ReviewSeverity = ReviewSeverity.NONE
    revised_code: str | None = None
