from sqlalchemy.orm import Session

from app.analyzers.security_analyzer import SecurityAnalyzer
from app.collectors.base import BaseCollector
from app.collectors.eventlog_collector import EventLogCollector
from app.collectors.firewall_collector import FirewallCollector
from app.collectors.network_collector import NetworkCollector
from app.collectors.ports_collector import PortsCollector
from app.collectors.process_collector import ProcessCollector
from app.collectors.services_collector import ServicesCollector
from app.collectors.system_collector import SystemCollector
from app.collectors.update_collector import UpdateCollector
from app.recommendations.engine import RecommendationEngine
from app.repositories.finding_repository import FindingRepository
from app.repositories.scan_repository import ScanRepository
from app.risk.scoring import RiskAssessmentEngine
from app.rules.evaluator import RuleEvaluator
from app.services.finding_service import FindingService
from app.services.recommendation_service import RecommendationService
from app.services.report_service import ReportService
from app.services.scan_service import ScanService


def build_collectors() -> list[BaseCollector]:
    return [
        SystemCollector(),
        FirewallCollector(),
        PortsCollector(),
        ServicesCollector(),
        UpdateCollector(),
        NetworkCollector(),
        EventLogCollector(),
        ProcessCollector(),
    ]


def build_scan_service(db: Session) -> ScanService:
    return ScanService(
        collectors=build_collectors(),
        analyzer=SecurityAnalyzer(),
        evaluator=RuleEvaluator(),
        risk_engine=RiskAssessmentEngine(),
        recommendation_engine=RecommendationEngine(),
        finding_repo=FindingRepository(db),
        scan_repo=ScanRepository(db),
    )


def build_finding_service(db: Session) -> FindingService:
    return FindingService(repository=FindingRepository(db))


def build_recommendation_service() -> RecommendationService:
    return RecommendationService()


def build_report_service(db: Session) -> ReportService:
    return ReportService(repository=FindingRepository(db))
