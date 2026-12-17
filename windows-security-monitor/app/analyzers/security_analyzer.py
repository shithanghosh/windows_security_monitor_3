from datetime import datetime, timezone
from typing import Any

from app.analyzers.base import BaseAnalyzer


class SecurityAnalyzer(BaseAnalyzer):
    def normalize(self, raw_evidence: dict[str, Any]) -> dict[str, Any]:
        normalized = dict(raw_evidence)
        normalized["normalized"] = True
        normalized["normalized_at"] = datetime.now(timezone.utc).isoformat()
        return normalized
