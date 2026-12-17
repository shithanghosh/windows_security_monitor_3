import logging

from apscheduler.schedulers.background import BackgroundScheduler

from app.bootstrap import build_scan_service
from app.core.config import settings
from app.core.context import ExecutionContext
from app.persistence.database import SessionLocal

logger = logging.getLogger(__name__)


def run_scheduled_scan() -> None:
    """Executes one baseline scan with an isolated database session."""
    ctx = ExecutionContext.create(
        source="SCHEDULER",
        operation="scheduled_baseline_scan",
    )
    db = SessionLocal()
    try:
        service = build_scan_service(db)
        service.run_baseline_scan(ctx)
    except Exception:
        logger.exception(
            "Scheduled scan failed",
            extra={
                "correlation_id": ctx.correlation_id,
                "request_id": ctx.request_id,
                "operation": ctx.operation,
                "source": ctx.source,
                "status": "FAILED",
            },
        )
    finally:
        db.close()


def create_scheduler() -> BackgroundScheduler:
    """Builds a background scheduler that prevents overlapping scan runs."""
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        run_scheduled_scan,
        trigger="interval",
        seconds=settings.SCAN_INTERVAL_SECONDS,
        id="windows_baseline_scan",
        max_instances=1,  # Blocks a new scan if the previous one is still running
        coalesce=True,    # Skips backlog pileups if the PC wakes from sleep
        replace_existing=True,
    )
    return scheduler