from orchestrator.orchestrator import Orchestrator


def test_pipeline_returns_final_output() -> None:
    output = Orchestrator().run("Build a task summarizer")

    assert output.design.component_name
    assert "def solve_task" in output.code.code
    assert output.tests.test_code
    assert output.results.failed >= 0
