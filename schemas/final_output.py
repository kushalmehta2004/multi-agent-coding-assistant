from pydantic import BaseModel

from schemas.code_output import DeveloperOutput
from schemas.constants import PipelineStatus
from schemas.design_spec import ArchitectOutput
from schemas.execution_result import ExecutionResult
from schemas.review_output import ReviewerOutput
from schemas.test_output import TesterOutput


class FinalOutput(BaseModel):
    design: ArchitectOutput
    code: DeveloperOutput
    review: ReviewerOutput
    tests: TesterOutput
    results: ExecutionResult
    revisions_used: int
    status: PipelineStatus = PipelineStatus.COMPLETED
