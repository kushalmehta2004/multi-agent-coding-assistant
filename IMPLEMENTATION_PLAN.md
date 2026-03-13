# Multi-Agent Coding Assistant Implementation Plan

Source: derived from `MultiAgent_Coding_Assistant_PRD_Design.docx` in this workspace.

## Delivery Approach

Build the project in vertical phases so each milestone produces a runnable increment. The recommended v1 path is Python 3.11+, FastAPI backend, Streamlit UI for fastest delivery, Pydantic v2 for typed handoffs, and Docker-based local sandbox execution with an interface that can later swap to E2B.

## Phase 0 - Product And Technical Decisions

Objective: lock the v1 decisions that the PRD leaves configurable so implementation does not drift.

Implementation list:
- Confirm the v1 UI path: Streamlit for fastest portfolio delivery, or FastAPI + React if full-stack depth matters more than speed.
- Confirm the orchestration approach: custom Python orchestrator class first, with CrewAI/AutoGen only if needed later.
- Confirm the primary LLM provider and model abstraction strategy so OpenAI and Anthropic can both be supported via configuration.
- Confirm the sandbox strategy: Docker subprocess for local development, with an executor interface that can support E2B later.
- Define time budgets for each pipeline stage so the end-to-end target stays under 90 seconds.
- Define what counts as a "critical issue" for triggering the revision loop.

Deliverables:
- Finalized architecture decisions.
- Initial milestone scope for v1.0.
- Definition of done for each agent and for the full pipeline.

Exit criteria:
- All optional technology choices in the PRD are reduced to one v1 path.

## Phase 1 - Project Foundation And Scaffolding

Status: Complete

Objective: create the repository structure and local developer workflow.

Implementation list:
- Create the project folder layout from the design doc: `agents`, `orchestrator`, `schemas`, `executor`, `ui`, `prompts`, and `tests`.
- Add `pyproject.toml` or `requirements.txt`, `.env.example`, `.gitignore`, `README.md`, and `Dockerfile`.
- Set up configuration loading for API keys, model names, sandbox mode, log level, and max revisions.
- Add a small `main.py` entry point that can run the pipeline from the command line.
- Add base logging setup using Rich so agent boundaries and execution stages are visible.
- Add linting, formatting, and test commands.

Deliverables:
- Runnable local scaffold.
- Environment configuration flow.
- Standard developer commands for run, test, and lint.

Exit criteria:
- A developer can clone the repo, install dependencies, set `.env`, and start the app without manual code changes.

Completion notes:
- Implemented repository scaffold, config loading, CLI entry point, UI stub, Dockerfile, `.env.example`, `.gitignore`, and README.
- Added test execution with `pytest` and import bootstrap for local test runs.
- Added linting and formatting setup with `ruff` via `pyproject.toml`.
- Verified baseline commands run successfully for CLI and tests.

## Phase 2 - Shared Contracts And Core Data Models

Status: Complete

Objective: implement the typed communication layer that every agent and the orchestrator will use.

Subtasks:
1. Upgrade all core handoff schemas with stricter field validation and defaults.
2. Define shared enums/constants for pipeline, review, and execution statuses.
3. Add reusable validation helpers for fail-fast schema checking.
4. Add serialization helpers for dict/JSON handoff logging and UI rendering.
5. Add unit tests covering all schemas, helper utilities, and round-trip serialization.

Implementation list:
- Create Pydantic models for `TaskInput`, `ArchitectOutput`, `DeveloperOutput`, `ReviewerOutput`, `TesterOutput`, `ExecutionResult`, and `FinalOutput`.
- Add schema validation helpers so agent outputs fail fast when malformed.
- Define enums or constants for pipeline status, review severity, and execution states.
- Add serialization helpers so each handoff can be logged and rendered consistently in the UI.
- Add unit tests for every schema and validation rule.

Deliverables:
- Stable inter-agent contract layer.
- Validation and serialization utilities.

Exit criteria:
- Every expected handoff object can be validated, serialized, and reloaded without ambiguity.

Completion notes:
- Strengthened all Phase 2 schemas with field constraints, normalization, and default factories.
- Added enums in `schemas/constants.py`: `PipelineStatus`, `ReviewSeverity`, and `ExecutionState`.
- Added validation helpers in `schemas/validation.py`: `validate_payload` and `ensure_instance`.
- Added serialization helpers in `schemas/serialization.py` for dict/JSON round trips.
- Added comprehensive tests in `tests/test_schemas.py` for schema validation and serialization behavior.
- Verified with `ruff check .` and `pytest -q` (all passing).

## Phase 3 - Base Agent Infrastructure And Prompt Layer

Objective: build the reusable LLM calling layer before writing agent-specific logic.

Implementation list:
- Create `BaseAgent` with shared prompt assembly, model invocation, retries, timeout handling, and structured output parsing.
- Implement provider abstraction so the same agent interface can call OpenAI or Anthropic via configuration.
- Add prompt files or prompt builders for Architect, Developer, Reviewer, and Tester.
- Add error handling for invalid model responses, partial outputs, and rate limit retries.
- Add usage logging for latency, token usage if available, and failure reasons.

Deliverables:
- Shared agent runtime.
- Versioned prompts per role.
- Provider-agnostic LLM adapter.

Exit criteria:
- A single test harness can call each prompt + schema pair and receive validated structured output.

## Phase 4 - Agent Implementations

Objective: implement each specialized agent according to the PRD.

Implementation list:
- Build the Architect Agent to convert a natural-language task into a structured design spec with signatures, dependencies, and edge cases.
- Build the Developer Agent to generate Python code from the architect spec and support a revision mode driven by reviewer issues.
- Build the Reviewer Agent to analyze code against the task and design spec, returning approval status, issues, suggestions, and optional minor fixes.
- Build the Tester Agent to generate a pytest suite from the approved code and architect edge cases.
- Add focused unit tests for each agent using mocked provider responses.

Deliverables:
- Four working agents with stable interfaces.
- Role-specific prompts aligned with the schema contracts.

Exit criteria:
- Each agent can run independently with mocked inputs and produce valid outputs that match the design doc.

## Phase 5 - Orchestrator And Revision Workflow

Objective: connect the agents into the sequential pipeline described in the system design.

Implementation list:
- Implement the `Orchestrator.run(task)` flow: Architect -> Developer -> Reviewer -> revision loop -> Tester -> Executor.
- Add max revision enforcement with a hard cap of 2 cycles.
- Persist per-step outputs in an in-memory run object so the UI can display full conversation history.
- Add step-level timing, error capture, and recovery behavior.
- Decide how to handle `revised_code` from the Reviewer: apply directly for minor fixes or route everything back through the Developer for consistency.
- Add integration tests for approved-on-first-pass, approved-after-revision, and best-attempt-after-max-revisions paths.

Deliverables:
- End-to-end orchestration engine.
- Revision loop implementation.
- Run history model for UI consumption.

Exit criteria:
- The full pipeline can complete using mocked LLM responses and produces a complete `FinalOutput` object.

## Phase 6 - Sandboxed Code And Test Execution

Objective: safely execute generated code and pytest output without using the host environment directly.

Implementation list:
- Define an executor interface used by the orchestrator.
- Implement Docker-based local execution that writes generated code and tests into an isolated working directory and runs pytest inside the container.
- Capture stdout, stderr, pass count, fail count, and structured error details.
- Add execution timeouts, memory limits, and network restrictions where possible.
- Add a fallback local executor only for development if Docker is unavailable, and clearly mark it as less isolated.
- Add tests for execution success, syntax failures, failing tests, and timeout behavior.

Deliverables:
- Sandboxed execution module.
- Normalized execution result contract.

Exit criteria:
- Generated code and tests can be executed in isolation and reported back in a structured format.

## Phase 7 - User Interface And Run Visibility

Objective: expose the pipeline in a UI that satisfies the PRD acceptance criteria.

Implementation list:
- Build the task input screen for natural-language feature requests and bug descriptions.
- Show each agent's output as a separate stage with clear labels and timestamps.
- Render the Architect plan, Developer code, Reviewer notes, Tester suite, and execution results in distinct sections.
- Add syntax-highlighted code blocks and copy buttons for final code and tests.
- Show revision cycles as separate versions in the run log.
- Add session-only task history.
- Display execution status, pass/fail counts, and error traces clearly.

Deliverables:
- Functional v1 interface.
- Full pipeline observability for portfolio demos.

Exit criteria:
- A user can submit a task, watch the full run, inspect every agent output, and copy the final code and test suite.

## Phase 8 - Quality, Performance, And Hardening

Objective: make the system reliable enough for demo use and portfolio presentation.

Implementation list:
- Add end-to-end tests covering at least three task types from the PRD: utility function, class, and API endpoint.
- Measure and reduce latency so typical runs stay under 90 seconds.
- Add prompt regression fixtures so schema shape and output quality remain stable.
- Add failure handling for model errors, malformed outputs, sandbox failures, and empty reviewer/tester results.
- Review security boundaries around generated code execution and secret handling.
- Add structured logs that make it obvious where a run failed.

Deliverables:
- Hardened v1 pipeline.
- Performance baseline and known limits.
- Better failure diagnostics.

Exit criteria:
- The system consistently completes representative demo runs within the target budget and fails transparently when it cannot.

## Phase 9 - Documentation, Demo Assets, And Release Packaging

Objective: turn the working system into a strong portfolio project.

Implementation list:
- Write a README that explains the architecture, agent roles, revision loop, sandbox strategy, and setup instructions.
- Add a pipeline diagram matching the PRD system flow.
- Record or prepare a demo run showing input to tested output.
- Document one example where the Reviewer catches a real issue and the revision loop improves the code.
- Add sample prompts or canned demo tasks.
- Finalize Docker usage and local run instructions.

Deliverables:
- Complete project documentation.
- Demo-ready assets.
- Release-ready repository.

Exit criteria:
- A reviewer can understand, run, and evaluate the project from the repository alone.

## Recommended Build Order

1. Phase 0
2. Phase 1
3. Phase 2
4. Phase 3
5. Phase 4
6. Phase 5
7. Phase 6
8. Phase 7
9. Phase 8
10. Phase 9

## Suggested MVP Cut

If the goal is to ship the fastest credible portfolio version, the MVP should include:
- Streamlit UI instead of React.
- Custom orchestrator instead of CrewAI or AutoGen.
- One primary LLM provider with configuration hooks for a second later.
- Docker local sandbox before E2B integration.
- Session-only history with no database.

That MVP still satisfies the core PRD: natural-language input, 4-agent pipeline, revision loop, sandbox test execution, visible logs, and copyable final output.