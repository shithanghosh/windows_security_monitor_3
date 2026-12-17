from typing import Any

from app.collectors.base import BaseCollector


class NetworkCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "network_connections",
            "check_id": "WIN-NET-003",
            "observed_state": {"active_connections": 45, "suspicious_outbound": True},
        }
