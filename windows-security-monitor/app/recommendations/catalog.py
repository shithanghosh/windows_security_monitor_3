from typing import Any

RECOMMENDATION_CATALOG: dict[str, dict[str, Any]] = {
    "WIN-FW-001": {
        "action": "Review and enable the Public firewall profile",
        "requires_approval": True,
        "automatic_remediation": False,
    },
    "WIN-NET-002": {
        "action": "Restrict unnecessary exposed ports via Firewall rules",
        "requires_approval": True,
        "automatic_remediation": False,
    },
    "WIN-NET-003": {
        "action": "Investigate unexpected outbound connections and map to originating process",
        "requires_approval": True,
        "automatic_remediation": False,
    },
    "WIN-SRV-001": {
        "action": "Add quotation marks to service binary paths",
        "requires_approval": True,
        "automatic_remediation": False,
    },
    "WIN-UPD-001": {
        "action": "Install applicable security updates immediately",
        "requires_approval": True,
        "automatic_remediation": False,
    },
    "WIN-EVT-001": {
        "action": "Review suspicious login patterns in Event Viewer (Security Log 4625)",
        "requires_approval": True,
        "automatic_remediation": False,
    },
}
