from agents.base_agent import BaseAgent
from schemas.code_output import DeveloperOutput
from schemas.design_spec import ArchitectOutput
from schemas.test_output import TesterOutput


class TesterAgent(BaseAgent):
    def __init__(self) -> None:
        super().__init__("Tester")

    def run(self, task: str, design: ArchitectOutput, code: DeveloperOutput) -> TesterOutput:
        self.log("Generating pytest suite")
        test_code = (
            "import pytest\n\n"
            "from generated_solution import solve_task\n\n"
            "def test_solve_task_happy_path():\n"
            "    result = solve_task('demo')\n"
            "    assert result['status'] == 'ok'\n\n"
            "def test_solve_task_empty_input():\n"
            "    with pytest.raises(ValueError):\n"
            "        solve_task('')\n"
        )
        return TesterOutput(
            test_code=test_code,
            test_cases_described=[
                "Happy path returns success payload",
                "Empty input raises ValueError",
            ],
        )
