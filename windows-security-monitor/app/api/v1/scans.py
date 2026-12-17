from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session

from app.bootstrap import build_scan_service
from app.core.context import ExecutionContext
from app.models.scan import ScanResult
from app.persistence.database import get_db

router = APIRouter()


@router.post("/scans/start", response_model=ScanResult)
def start_scan(
    db: Session = Depends(get_db),
    x_correlation_id: str | None = Header(default=None),
) -> ScanResult:
    ctx = ExecutionContext.create(
        source="REST_API", operation="start_scan", correlation_id=x_correlation_id
    )
    service = build_scan_service(db)
    return service.run_baseline_scan(ctx)
