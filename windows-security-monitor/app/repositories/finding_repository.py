from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.exceptions import DependencyError
from app.models.finding import Finding, RecommendationAction
from app.persistence.models import DBFinding


class FindingRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def save_finding(self, finding: Finding) -> DBFinding:
        try:
            db_finding = DBFinding(
                finding_id=finding.finding_id,
                check_id=finding.check_id,
                title=finding.title,
                severity=finding.severity,
                confidence=finding.confidence,
                status=finding.status,
                rec_action=finding.recommendation.action,
                rec_requires_approval=finding.recommendation.requires_approval,
                rec_automatic_remediation=finding.recommendation.automatic_remediation,
            )
            self._db.add(db_finding)
            self._db.commit()
            self._db.refresh(db_finding)
            return db_finding
        except SQLAlchemyError as exc:
            self._db.rollback()
            raise DependencyError("Failed to persist finding") from exc

    def get_all_findings(self) -> list[Finding]:
        try:
            records = self._db.query(DBFinding).all()
            return [
                Finding(
                    finding_id=r.finding_id,
                    check_id=r.check_id,
                    title=r.title,
                    severity=r.severity,
                    confidence=r.confidence,
                    status=r.status,
                    recommendation=RecommendationAction(
                        action=r.rec_action,
                        requires_approval=r.rec_requires_approval,
                        automatic_remediation=r.rec_automatic_remediation,
                    ),
                )
                for r in records
            ]
        except SQLAlchemyError as exc:
            raise DependencyError("Failed to query findings") from exc
