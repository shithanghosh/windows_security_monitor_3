from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.bootstrap import build_finding_service
from app.models.finding import Finding
from app.persistence.database import get_db

router = APIRouter()


@router.get("/findings", response_model=list[Finding])
def get_findings(db: Session = Depends(get_db)) -> list[Finding]:
    return build_finding_service(db).list_findings()
