from typing import Any

from app.collectors.base import BaseCollector


class PortsCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "open_ports",
            "check_id": "WIN-NET-002",
            "observed_state": {"tcp_listening": [135, 445, 3389], "high_risk_exposed": True},
        }
