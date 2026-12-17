from datetime import datetime, timezone

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.exceptions import DependencyError
from app.persistence.models import DBScan


class ScanRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def save_scan(self, scan_id: str, status: str, findings_count: int) -> DBScan:
        try:
            record = DBScan(
                scan_id=scan_id,
                timestamp=datetime.now(timezone.utc),
                status=status,
                findings_count=findings_count,
            )
            self._db.add(record)
            self._db.commit()
            self._db.refresh(record)
            return record
        except SQLAlchemyError as exc:
            self._db.rollback()
            raise DependencyError("Failed to persist scan record") from exc
