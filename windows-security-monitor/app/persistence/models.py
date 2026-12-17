from datetime import datetime, timezone

from sqlalchemy import Boolean, DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.persistence.database import Base


class DBFinding(Base):
    __tablename__ = "findings"

    finding_id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    check_id: Mapped[str] = mapped_column(String, index=True, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    severity: Mapped[str] = mapped_column(String, nullable=False)
    confidence: Mapped[str] = mapped_column(String, nullable=False)
    status: Mapped[str] = mapped_column(String, nullable=False)
    rec_action: Mapped[str] = mapped_column(String, nullable=False)
    rec_requires_approval: Mapped[bool] = mapped_column(Boolean, nullable=False)
    rec_automatic_remediation: Mapped[bool] = mapped_column(Boolean, nullable=False)


class DBScan(Base):
    __tablename__ = "scans"

    scan_id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    timestamp: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc), nullable=False
    )
    status: Mapped[str] = mapped_column(String, nullable=False)
    findings_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
