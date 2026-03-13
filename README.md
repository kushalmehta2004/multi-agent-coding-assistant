# Multi-Agent Coding Assistant

This repository contains the Phase 1 foundation for the Multi-Agent Coding Assistant described in the PRD and system design document.

## Phase 1 Status

Phase 1 is complete.

Completed in this phase:
- Repository scaffold and package layout
- Environment configuration flow via `.env.example` and `config.py`
- CLI entry point in `main.py`
- Streamlit UI stub in `ui/app.py`
- Baseline orchestrator and agent flow for wiring validation
- Rich-based stage logging in the shared agent base class
- Test setup with `pytest`
- Linting and formatting setup with `ruff`
- Dockerfile and repository hygiene files

## Project Structure

- `agents/`: role-specific agent implementations
- `orchestrator/`: pipeline control flow
- `schemas/`: Pydantic data contracts
- `executor/`: generated code execution utilities
- `ui/`: Streamlit entry point
- `prompts/`: prompt templates per agent role
- `tests/`: test and pytest bootstrap files

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Copy the environment template:
   - `Copy-Item .env.example .env -Force`

## Developer Commands

- Run the CLI:
  - `python main.py --task "Write a function that parses CSV and returns a summary dict"`
- Run the UI:
  - `streamlit run ui/app.py`
- Run tests:
  - `pytest -q`
- Run lint checks:
  - `ruff check .`
- Run auto-formatting:
  - `ruff format .`

## Current Implementation Boundary

The current pipeline is intentionally scaffolded for Phase 1 and early Phase 2 work:
- agent behavior is still mock/deterministic
- real provider-backed LLM execution is not implemented yet
- sandbox execution is still scaffold mode, not Docker-isolated runtime execution
- UI shows pipeline stages but does not yet include full run history, revision timeline, or copy actions

## Next Phase

The next step is Phase 3: build the reusable BaseAgent runtime with provider abstraction, prompt assembly, structured output parsing, and error handling for live LLM-backed execution.
