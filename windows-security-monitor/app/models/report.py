from datetime import datetime
from pydantic import BaseModel

from app.models.finding import Finding


class BaselineReport(BaseModel):
    report_id: str
    generated_at: datetime
    total_findings: int
    critical_count: int
    high_count: int
    medium_count: int
    low_count: int
    baseline_passed: bool
    findings_summary: list[Finding]
