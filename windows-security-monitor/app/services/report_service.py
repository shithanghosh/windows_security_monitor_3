from datetime import datetime, timezone
import uuid

from app.models.report import BaselineReport
from app.repositories.finding_repository import FindingRepository


class ReportService:
    def __init__(self, repository: FindingRepository) -> None:
        self._repository = repository

    def generate_latest_report(self) -> BaselineReport:
        findings = self._repository.get_all_findings()
        critical = sum(1 for f in findings if f.severity == "CRITICAL")
        high = sum(1 for f in findings if f.severity == "HIGH")
        medium = sum(1 for f in findings if f.severity == "MEDIUM")
        low = sum(1 for f in findings if f.severity == "LOW")
        return BaselineReport(
            report_id=f"RPT-{uuid.uuid4().hex[:6].upper()}",
            generated_at=datetime.now(timezone.utc),
            total_findings=len(findings),
            critical_count=critical,
            high_count=high,
            medium_count=medium,
            low_count=low,
            baseline_passed=(critical == 0 and high == 0),
            findings_summary=findings,
        )
