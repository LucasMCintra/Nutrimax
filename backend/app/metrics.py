"""Prometheus metrics for the Nutrimax AI provider."""

from __future__ import annotations

import time
from prometheus_client import Counter, Gauge, Histogram

# Define metrics
AI_ANALYSIS_LATENCY = Histogram(
    "ai_analysis_latency_seconds", "Latency of AI analysis", ["provider", "model"]
)

AI_ANALYSIS_RETRIES = Counter(
    "ai_analysis_retries_total", "Total number of retries for AI analysis", ["provider"]
)

AI_ANALYSIS_HTTP_STATUS = Counter(
    "ai_analysis_http_status_total",
    "HTTP status codes for AI analysis",
    ["provider", "status"],
)

AI_ANALYSIS_IMAGE_SIZE = Gauge(
    "ai_analysis_image_size_bytes", "Size of image sent to AI analysis", ["provider"]
)

AI_ANALYSIS_MODEL_USED = Gauge(
    "ai_analysis_model_used", "Model used for AI analysis", ["provider", "model"]
)

PROCESS_UPTIME_GAUGE = Gauge("process_uptime_seconds", "Process uptime in seconds")

# Process start time, used to calculate uptime
PROCESS_START_TIME = time.time()


def start_uptime_tracker():
    """Start a background task that updates the process uptime gauge."""
    import asyncio

    async def _track_uptime():
        while True:
            uptime = time.time() - PROCESS_START_TIME
            PROCESS_UPTIME_GAUGE.set(uptime)
            await asyncio.sleep(1)

    # Start the background task
    asyncio.create_task(_track_uptime())


def record_metrics(
    start_time: float,
    attempts: int,
    http_status: int | None,
    provider: str,
    model: str,
    image_size: int,
) -> None:
    """Record metrics for AI analysis."""
    latency = time.time() - start_time
    AI_ANALYSIS_LATENCY.labels(provider=provider, model=model).observe(latency)
    AI_ANALYSIS_RETRIES.labels(provider=provider).inc(attempts - 1)
    AI_ANALYSIS_HTTP_STATUS.labels(provider=provider, status=http_status).inc(1)
    AI_ANALYSIS_IMAGE_SIZE.labels(provider=provider).set(image_size)
    AI_ANALYSIS_MODEL_USED.labels(provider=provider, model=model).set(1)
