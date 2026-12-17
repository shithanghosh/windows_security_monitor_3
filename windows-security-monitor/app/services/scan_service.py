from datetime import datetime, timezone
import logging
import time
import uuid

from app.analyzers.base import BaseAnalyzer
from app.collectors.base import BaseCollector
from app.core.context import ExecutionContext
from app.models.finding import Finding
from app.models.scan import ScanResult
from app.recommendations.engine import RecommendationEngine
from app.repositories.finding_repository import FindingRepository
from app.repositories.scan_repository import ScanRepository
from app.risk.scoring import RiskAssessmentEngine
from app.rules.evaluator import RuleEvaluator

logger = logging.getLogger(__name__)


class ScanService:
    """Orchestrates the full monitoring pipeline independent of transport."""

    def __init__(
        self,
        collectors: list[BaseCollector],
        analyzer: BaseAnalyzer,
        evaluator: RuleEvaluator,
        risk_engine: RiskAssessmentEngine,
        recommendation_engine: RecommendationEngine,
        finding_repo: FindingRepository,
        scan_repo: ScanRepository,
    ) -> None:
        self._collectors = collectors
        self._analyzer = analyzer
        self._evaluator = evaluator
        self._risk_engine = risk_engine
        self._recommendation_engine = recommendation_engine
        self._finding_repo = finding_repo
        self._scan_repo = scan_repo

    def run_baseline_scan(self, ctx: ExecutionContext) -> ScanResult:
        start = time.perf_counter()
        scan_id = f"SCN-{uuid.uuid4().hex[:6].upper()}"
        findings: list[Finding] = []

        for collector in self._collectors:
            raw_evidence = collector.collect()
            normalized = self._analyzer.normalize(raw_evidence)
            violation = self._evaluator.evaluate(normalized)
            if violation:
                assessed = self._risk_engine.calculate_risk(violation)
                finding = self._recommendation_engine.generate(assessed)
                self._finding_repo.save_finding(finding)
                findings.append(finding)

        self._scan_repo.save_scan(
            scan_id=scan_id, status="COMPLETED", findings_count=len(findings)
        )
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        logger.info(
            "Baseline scan completed",
            extra={
                "correlation_id": ctx.correlation_id,
                "request_id": ctx.request_id,
                "operation": ctx.operation,
                "source": ctx.source,
                "duration_ms": duration_ms,
                "status": "SUCCESS",
            },
        )
        return ScanResult(
            scan_id=scan_id,
            timestamp=datetime.now(timezone.utc),
            status="COMPLETED",
            findings_count=len(findings),
            findings_generated=findings,
        )
