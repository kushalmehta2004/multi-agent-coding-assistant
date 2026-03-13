from enum import StrEnum


class PipelineStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class ReviewSeverity(StrEnum):
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ExecutionState(StrEnum):
    NOT_RUN = "not_run"
    SUCCESS = "success"
    FAILED = "failed"
    TIMEOUT = "timeout"
