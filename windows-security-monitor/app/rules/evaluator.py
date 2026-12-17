from typing import Any

from app.rules.registry import RULES_REGISTRY


class RuleEvaluator:
    """Evaluates normalized evidence strictly for rule violations."""

    def evaluate(self, normalized_evidence: dict[str, Any]) -> dict[str, Any] | None:
        check_id = normalized_evidence.get("check_id")
        state = normalized_evidence.get("observed_state", {})
        if not isinstance(check_id, str):
            return None

        rule = RULES_REGISTRY.get(check_id)
        if not rule:
            return None

        violated = False
        if check_id == "WIN-FW-001" and state.get("enabled") is False:
            violated = True
        elif check_id == "WIN-NET-002" and state.get("high_risk_exposed") is True:
            violated = True
        elif check_id == "WIN-NET-003" and state.get("suspicious_outbound") is True:
            violated = True
        elif check_id == "WIN-SRV-001" and state.get("unquoted_service_paths_found", 0) > 0:
            violated = True
        elif check_id == "WIN-UPD-001" and state.get("missing_security_updates", 0) > 0:
            violated = True
        elif check_id == "WIN-EVT-001" and state.get("failed_login_attempts", 0) > 10:
            violated = True

        if violated:
            return {"check_id": check_id, "title": rule.title, "violation": True}
        return None
