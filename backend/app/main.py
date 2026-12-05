from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import router
from app.core.config import settings
from app.metrics import start_uptime_tracker

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="API do sistema Nutrimax.",
)


@app.on_event("startup")
def _startup() -> None:
    start_uptime_tracker()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip() for origin in settings.cors_origins.split(",") if origin.strip()
    ],
    allow_origin_regex=settings.cors_origin_regex,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix=settings.api_v1_prefix)
