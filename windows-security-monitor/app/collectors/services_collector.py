from typing import Any

from app.collectors.base import BaseCollector


class ServicesCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "windows_services",
            "check_id": "WIN-SRV-001",
            "observed_state": {"unquoted_service_paths_found": 1},
        }
