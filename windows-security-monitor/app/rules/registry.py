from app.rules.models import SecurityRule

RULES_REGISTRY: dict[str, SecurityRule] = {
    "WIN-FW-001": SecurityRule(
        check_id="WIN-FW-001",
        title="Windows Firewall is disabled",
        condition_key="enabled",
        condition_value=False,
    ),
    "WIN-NET-002": SecurityRule(
        check_id="WIN-NET-002",
        title="High-risk TCP/UDP ports exposed",
        condition_key="high_risk_exposed",
        condition_value=True,
    ),
    "WIN-NET-003": SecurityRule(
        check_id="WIN-NET-003",
        title="Suspicious outbound network connections detected",
        condition_key="suspicious_outbound",
        condition_value=True,
    ),
    "WIN-SRV-001": SecurityRule(
        check_id="WIN-SRV-001",
        title="Unquoted service paths detected",
        condition_key="unquoted_service_paths_found",
        condition_value=">0",
    ),
    "WIN-UPD-001": SecurityRule(
        check_id="WIN-UPD-001",
        title="Missing critical security updates",
        condition_key="missing_security_updates",
        condition_value=">0",
    ),
    "WIN-EVT-001": SecurityRule(
        check_id="WIN-EVT-001",
        title="Repeated authentication failures",
        condition_key="failed_login_attempts",
        condition_value=">10",
    ),
}
