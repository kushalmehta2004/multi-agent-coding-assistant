from agents.architect import ArchitectAgent
from agents.developer import DeveloperAgent
from agents.reviewer import ReviewerAgent
from agents.tester import TesterAgent
from config import get_settings
from executor.local_exec import LocalExecutor
from schemas.final_output import FinalOutput


class Orchestrator:
    def __init__(
        self,
        architect: ArchitectAgent | None = None,
        developer: DeveloperAgent | None = None,
        reviewer: ReviewerAgent | None = None,
        tester: TesterAgent | None = None,
        executor: LocalExecutor | None = None,
    ) -> None:
        self.settings = get_settings()
        self.architect = architect or ArchitectAgent()
        self.developer = developer or DeveloperAgent()
        self.reviewer = reviewer or ReviewerAgent()
        self.tester = tester or TesterAgent()
        self.executor = executor or LocalExecutor()

    def run(self, task: str) -> FinalOutput:
        design = self.architect.run(task)
        code = self.developer.run(task, design)
        review = self.reviewer.run(task, design, code)

        revisions_used = 0
        for _ in range(self.settings.max_revisions):
            if review.approved:
                break
            code = self.developer.revise(code, review.issues)
            review = self.reviewer.run(task, design, code)
            revisions_used += 1

        tests = self.tester.run(task, design, code)
        results = self.executor.execute(code.code, tests.test_code)
        return FinalOutput(
            design=design,
            code=code,
            review=review,
            tests=tests,
            results=results,
            revisions_used=revisions_used,
        )
