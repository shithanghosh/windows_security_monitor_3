from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, Request  # type: ignore[reportMissingImports]
from fastapi.responses import JSONResponse, RedirectResponse  # type: ignore[reportMissingImports]

from app.api.v1 import findings, health, recommendations, reports, scans
from app.core.config import settings
from app.core.exceptions import ResourceNotFoundError, ServiceError, ValidationError
from app.core.logging import setup_logging
from app.persistence.database import Base, engine
from app.scheduler import create_scheduler

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    scheduler = None
    if settings.SCHEDULER_ENABLED:
        scheduler = create_scheduler()
        scheduler.start()
        logger.info(
            "Background scan scheduler started",
            extra={"operation": "startup", "source": "SCHEDULER", "status": "STARTED"},
        )
    try:
        yield
    finally:
        if scheduler and scheduler.running:
            scheduler.shutdown(wait=False)
            logger.info(
                "Background scan scheduler stopped",
                extra={"operation": "shutdown", "source": "SCHEDULER", "status": "STOPPED"},
            )

setup_logging()
Base.metadata.create_all(bind=engine)
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)


@app.exception_handler(ServiceError)
async def service_error_handler(request: Request, exc: ServiceError) -> JSONResponse:
    status_code = 500
    if isinstance(exc, ValidationError):
        status_code = 400
    elif isinstance(exc, ResourceNotFoundError):
        status_code = 404
    logger.error(
        "Handled service error", extra={"operation": request.url.path, "status": "FAILED"}
    )
    return JSONResponse(
        status_code=status_code,
        content={"error_code": exc.error_code, "message": exc.message},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception(
        "Unhandled error at API boundary",
        extra={"operation": request.url.path, "status": "FAILED"},
    )
    return JSONResponse(
        status_code=500,
        content={"error_code": "INTERNAL_ERROR", "message": "An unexpected error occurred."},
    )

@app.get("/", include_in_schema=False)
def root() -> RedirectResponse:
    return RedirectResponse(url="/docs")

app.include_router(health.router, prefix="/api/v1", tags=["System"])
app.include_router(scans.router, prefix="/api/v1", tags=["Scans"])
app.include_router(findings.router, prefix="/api/v1", tags=["Findings"])
app.include_router(recommendations.router, prefix="/api/v1", tags=["Recommendations"])
app.include_router(reports.router, prefix="/api/v1", tags=["Reports"])
