from typing import Any

from app.collectors.base import BaseCollector


class FirewallCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "windows_firewall",
            "check_id": "WIN-FW-001",
            "observed_state": {"profile": "Public", "enabled": False},
        }
