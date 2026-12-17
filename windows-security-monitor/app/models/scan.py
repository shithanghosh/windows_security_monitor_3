from datetime import datetime
from pydantic import BaseModel

from app.models.finding import Finding


class ScanResult(BaseModel):
    scan_id: str
    timestamp: datetime
    status: str
    findings_count: int
    findings_generated: list[Finding]
