from schemas.execution_result import ExecutionResult


class LocalExecutor:
    def execute(self, code: str, test_code: str) -> ExecutionResult:
        if not code.strip() or not test_code.strip():
            return ExecutionResult(
                stdout="",
                stderr="Missing code or tests",
                passed=0,
                failed=1,
                errors=["Code or tests were empty"],
            )

        return ExecutionResult(
            stdout="Execution skipped in scaffold mode.",
            stderr="",
            passed=0,
            failed=0,
            errors=[],
        )
