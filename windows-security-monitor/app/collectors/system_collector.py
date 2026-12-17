import platform
from typing import Any

from app.collectors.base import BaseCollector


class SystemCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "system_inventory",
            "check_id": "WIN-SYS-001",
            "observed_state": {
                "os": platform.system(),
                "release": platform.release(),
                "architecture": platform.machine(),
            },
        }
