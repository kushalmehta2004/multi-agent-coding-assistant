from agents.base_agent import BaseAgent
from schemas.design_spec import ArchitectOutput


class ArchitectAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__("Architect")

    def run(self, task: str) -> ArchitectOutput:
        self.log("Generating design spec")
        return ArchitectOutput(
            component_name="generated_component",
            design_summary=f"Plan for task: {task}",
            function_signatures=["def solve_task(input_data: str) -> dict:"],
            edge_cases=["empty input", "invalid data format"],
            dependencies=[],
        )
