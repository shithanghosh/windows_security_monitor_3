from fastapi import APIRouter

from app.bootstrap import build_recommendation_service
from app.models.recommendation import Recommendation

router = APIRouter()


@router.get("/recommendations", response_model=list[Recommendation])
def get_recommendations() -> list[Recommendation]:
    return build_recommendation_service().list_catalog()
