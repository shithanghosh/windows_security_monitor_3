from typing import Any


class EventLogAdapter:
    """Adapter for querying Windows Security and System Event Logs."""

    def get_events(
        self, log_type: str, event_id: int, hours_back: int = 24
    ) -> list[dict[str, Any]]:
        return []
