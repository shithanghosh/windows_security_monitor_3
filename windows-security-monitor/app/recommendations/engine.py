from typing import Any
import uuid

from app.models.finding import Finding, RecommendationAction
from app.recommendations.catalog import RECOMMENDATION_CATALOG


class RecommendationEngine:
    """Generates structured Finding objects from assessed risks."""

    def generate(self, assessed_risk: dict[str, Any]) -> Finding:
        check_id = str(assessed_risk.get("check_id", "UNKNOWN"))
        rec_data = RECOMMENDATION_CATALOG.get(
            check_id,
            {
                "action": "Investigate manually",
                "requires_approval": True,
                "automatic_remediation": False,
            },
        )
        return Finding(
            finding_id=f"FND-{uuid.uuid4().hex[:6].upper()}",
            check_id=check_id,
            title=str(assessed_risk.get("title", "Security finding")),
            severity=str(assessed_risk.get("severity", "MEDIUM")),
            confidence=str(assessed_risk.get("confidence", "MEDIUM")),
            status="OPEN",
            recommendation=RecommendationAction(**rec_data),
        )
