from agents.base_agent import BaseAgent
from schemas.code_output import DeveloperOutput
from schemas.design_spec import ArchitectOutput
from schemas.review_output import ReviewerOutput


class ReviewerAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__("Reviewer")

    def run(self, task: str, design: ArchitectOutput, code: DeveloperOutput) -> ReviewerOutput:
        self.log("Reviewing generated code")
        issues: list[str] = []

        if "raise ValueError" not in code.code and "empty" in " ".join(design.edge_cases):
            issues.append("Missing empty input validation")

        approved = len(issues) == 0
        suggestions = ["Add type-focused tests for edge cases"]
        return ReviewerOutput(
            approved=approved,
            issues=issues,
            suggestions=suggestions,
            revised_code=None,
        )
