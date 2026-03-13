from agents.base_agent import BaseAgent
from schemas.code_output import DeveloperOutput
from schemas.design_spec import ArchitectOutput


class DeveloperAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__("Developer")

    def run(self, task: str, design: ArchitectOutput) -> DeveloperOutput:
        self.log("Building implementation from design spec")
        code = (
            "def solve_task(input_data: str) -> dict:\n"
            "    if not input_data:\n"
            "        raise ValueError('input_data cannot be empty')\n"
            "    return {'task': input_data, 'status': 'ok'}\n"
        )
        return DeveloperOutput(
            code=code,
            explanation=f"Initial implementation for task: {task}",
            dependencies=design.dependencies,
        )

    def revise(self, previous_code: DeveloperOutput, issues: list[str]) -> DeveloperOutput:
        self.log("Revising code from reviewer feedback")
        revision_note = "\n# Revised after review: " + "; ".join(issues)
        return DeveloperOutput(
            code=previous_code.code + revision_note,
            explanation="Revised implementation after reviewer feedback.",
            dependencies=previous_code.dependencies,
        )
