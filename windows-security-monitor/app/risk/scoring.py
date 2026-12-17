from typing import Any


class RiskAssessmentEngine:
    """Assigns severity and confidence scores to confirmed violations."""

    RISK_MAP: dict[str, tuple[str, str]] = {
        "WIN-FW-001": ("HIGH", "HIGH"),
        "WIN-NET-002": ("CRITICAL", "HIGH"),
        "WIN-NET-003": ("HIGH", "MEDIUM"),
        "WIN-SRV-001": ("MEDIUM", "HIGH"),
        "WIN-UPD-001": ("HIGH", "HIGH"),
        "WIN-EVT-001": ("MEDIUM", "HIGH"),
    }

    def calculate_risk(self, rule_violation: dict[str, Any]) -> dict[str, Any]:
        scored = dict(rule_violation)
        check_id = str(scored.get("check_id", ""))
        severity, confidence = self.RISK_MAP.get(check_id, ("MEDIUM", "MEDIUM"))
        scored["severity"] = severity
        scored["confidence"] = confidence
        return scored
