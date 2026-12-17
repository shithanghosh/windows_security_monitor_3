from typing import Any

from app.analyzers.base import BaseAnalyzer


class NetworkAnalyzer(BaseAnalyzer):
    def normalize(self, raw_evidence: dict[str, Any]) -> dict[str, Any]:
        normalized = dict(raw_evidence)
        normalized["normalized"] = True
        return normalized
