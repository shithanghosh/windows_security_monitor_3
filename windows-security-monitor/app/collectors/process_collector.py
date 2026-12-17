from typing import Any

from app.collectors.base import BaseCollector


class ProcessCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "process_monitoring",
            "check_id": "WIN-PROC-001",
            "observed_state": {"unsigned_processes_detected": 0},
        }
