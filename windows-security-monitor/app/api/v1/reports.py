from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.bootstrap import build_report_service
from app.models.report import BaselineReport
from app.persistence.database import get_db

router = APIRouter()


@router.get("/reports/latest", response_model=BaselineReport)
def get_latest_report(db: Session = Depends(get_db)) -> BaselineReport:
    return build_report_service(db).generate_latest_report()
