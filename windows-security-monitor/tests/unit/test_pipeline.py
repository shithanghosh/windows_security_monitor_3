from app.analyzers.security_analyzer import SecurityAnalyzer
from app.recommendations.engine import RecommendationEngine
from app.risk.scoring import RiskAssessmentEngine
from app.rules.evaluator import RuleEvaluator


def test_firewall_disabled_generates_high_finding() -> None:
    analyzer = SecurityAnalyzer()
    evaluator = RuleEvaluator()
    risk_engine = RiskAssessmentEngine()
    rec_engine = RecommendationEngine()

    raw = {
        "module": "windows_firewall",
        "check_id": "WIN-FW-001",
        "observed_state": {"enabled": False},
    }
    normalized = analyzer.normalize(raw)
    assert normalized["normalized"] is True

    violation = evaluator.evaluate(normalized)
    assert violation is not None
    assert violation["violation"] is True

    scored = risk_engine.calculate_risk(violation)
    assert scored["severity"] == "HIGH"

    finding = rec_engine.generate(scored)
    assert finding.check_id == "WIN-FW-001"
    assert finding.recommendation.requires_approval is True
    assert finding.recommendation.automatic_remediation is False


def test_compliant_firewall_returns_no_violation() -> None:
    evaluator = RuleEvaluator()
    raw = {
        "module": "windows_firewall",
        "check_id": "WIN-FW-001",
        "observed_state": {"enabled": True},
    }
    assert evaluator.evaluate(raw) is None
