from app.models.recommendation import Recommendation
from app.recommendations.catalog import RECOMMENDATION_CATALOG


class RecommendationService:
    def list_catalog(self) -> list[Recommendation]:
        return [
            Recommendation(check_id=check_id, **data)
            for check_id, data in RECOMMENDATION_CATALOG.items()
        ]
