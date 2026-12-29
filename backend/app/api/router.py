from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Response, status
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.api.auth import router as auth_router
from app.api.client import router as client_router
from app.api.dashboard import router as dashboard_router
from app.api.progress import router as progress_router
from app.core.config import settings
from app.db import get_db

router = APIRouter()


@router.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready", tags=["Health"])
def readiness_check(db: Annotated[Session, Depends(get_db)]) -> dict[str, str]:
    try:
        db.execute(text("SELECT 1"))
    except Exception as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database is not ready",
        ) from error
    return {"status": "ready", "environment": settings.environment}


@router.get("/metrics", tags=["Metrics"])
def metrics() -> Response:
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


router.include_router(auth_router)
router.include_router(client_router)
router.include_router(dashboard_router)
router.include_router(progress_router)
