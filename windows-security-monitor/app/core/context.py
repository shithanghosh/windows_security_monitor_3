from dataclasses import dataclass
import uuid


@dataclass(frozen=True)
class ExecutionContext:
    """Immutable execution context propagated across service boundaries."""

    correlation_id: str
    request_id: str
    source: str
    operation: str
    tenant_id: str | None = None
    user_id: str | None = None
    job_id: str | None = None
    attempt: int = 1

    @classmethod
    def create(
        cls, source: str, operation: str, correlation_id: str | None = None
    ) -> "ExecutionContext":
        req_id = f"REQ-{uuid.uuid4().hex[:8].upper()}"
        corr_id = correlation_id or f"COR-{uuid.uuid4().hex[:8].upper()}"
        return cls(
            correlation_id=corr_id,
            request_id=req_id,
            source=source,
            operation=operation,
        )
