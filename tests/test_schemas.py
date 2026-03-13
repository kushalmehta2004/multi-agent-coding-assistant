import pytest

from schemas.code_output import DeveloperOutput
from schemas.constants import ExecutionState, PipelineStatus, ReviewSeverity
from schemas.design_spec import ArchitectOutput
from schemas.execution_result import ExecutionResult
from schemas.final_output import FinalOutput
from schemas.review_output import ReviewerOutput
from schemas.serialization import model_from_dict, model_from_json, model_to_dict, model_to_json
from schemas.task_input import TaskInput
from schemas.test_output import TesterOutput as OutputSchema
from schemas.validation import ensure_instance, validate_payload


def make_design() -> ArchitectOutput:
    return ArchitectOutput(
        component_name="task_component",
        design_summary="Simple task processor design",
        function_signatures=["def solve_task(input_data: str) -> dict:"],
        edge_cases=["empty input"],
        dependencies=[],
    )


def make_code() -> DeveloperOutput:
    return DeveloperOutput(
        code="def solve_task(input_data: str) -> dict:\n    return {'status': 'ok'}\n",
        explanation="Initial implementation",
        dependencies=[],
    )


def make_review() -> ReviewerOutput:
    return ReviewerOutput(
        approved=True,
        issues=[],
        suggestions=["Add edge-case tests"],
        severity=ReviewSeverity.NONE,
        revised_code=None,
    )


def make_tests() -> OutputSchema:
    return OutputSchema(
        test_code=(
            "import pytest\n\n"
            "def test_placeholder():\n"
            "    assert True\n"
        ),
        test_cases_described=["placeholder test"],
    )


def make_execution_result() -> ExecutionResult:
    return ExecutionResult(
        stdout="ok",
        stderr="",
        passed=1,
        failed=0,
        errors=[],
        state=ExecutionState.SUCCESS,
    )


def test_task_input_trims_and_validates() -> None:
    task_input = TaskInput(task="  Build parser  ")
    assert task_input.task == "Build parser"

    with pytest.raises(ValueError):
        TaskInput(task="  ")


def test_architect_output_requires_signatures() -> None:
    with pytest.raises(ValueError):
        ArchitectOutput(
            component_name="component",
            design_summary="summary",
            function_signatures=[],
            edge_cases=[],
            dependencies=[],
        )


def test_developer_output_minimum_fields() -> None:
    output = make_code()
    assert "def solve_task" in output.code
    assert output.dependencies == []


def test_reviewer_output_severity_enum() -> None:
    review = make_review()
    assert review.severity == ReviewSeverity.NONE


def test_tester_output_contract() -> None:
    tester_output = make_tests()
    assert "test_placeholder" in tester_output.test_code


def test_execution_result_contract() -> None:
    result = make_execution_result()
    assert result.passed == 1
    assert result.state == ExecutionState.SUCCESS


def test_final_output_with_pipeline_status() -> None:
    final_output = FinalOutput(
        design=make_design(),
        code=make_code(),
        review=make_review(),
        tests=make_tests(),
        results=make_execution_result(),
        revisions_used=0,
        status=PipelineStatus.COMPLETED,
    )
    assert final_output.status == PipelineStatus.COMPLETED


def test_validate_payload_and_ensure_instance() -> None:
    payload = {"task": "Build formatter", "context": "CLI utility"}
    validated = validate_payload(TaskInput, payload)
    assert isinstance(validated, TaskInput)

    same_instance = ensure_instance(TaskInput, validated)
    assert same_instance is validated

    from_dict = ensure_instance(TaskInput, payload)
    assert isinstance(from_dict, TaskInput)

    with pytest.raises(TypeError):
        ensure_instance(TaskInput, "invalid")


def test_serialization_roundtrip_for_model() -> None:
    final_output = FinalOutput(
        design=make_design(),
        code=make_code(),
        review=make_review(),
        tests=make_tests(),
        results=make_execution_result(),
        revisions_used=1,
        status=PipelineStatus.COMPLETED,
    )

    as_dict = model_to_dict(final_output)
    reloaded_from_dict = model_from_dict(FinalOutput, as_dict)
    assert reloaded_from_dict.revisions_used == 1

    as_json = model_to_json(final_output)
    reloaded_from_json = model_from_json(FinalOutput, as_json)
    assert reloaded_from_json.status == PipelineStatus.COMPLETED
