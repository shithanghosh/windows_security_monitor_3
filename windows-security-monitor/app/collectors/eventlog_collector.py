from typing import Any

from app.collectors.base import BaseCollector


class EventLogCollector(BaseCollector):
    def collect(self) -> dict[str, Any]:
        return {
            "module": "windows_event_logs",
            "check_id": "WIN-EVT-001",
            "observed_state": {"failed_login_attempts": 15, "audit_cleared_recently": False},
        }
