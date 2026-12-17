from typing import Any

from app.collectors.base import BaseCollector


class UpdateCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "windows_update",
            "check_id": "WIN-UPD-001",
            "observed_state": {"missing_security_updates": 3, "reboot_required": True},
        }
