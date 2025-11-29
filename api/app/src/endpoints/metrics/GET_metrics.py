from fastapi import APIRouter, Request, Response
from prometheus_client import Counter, Histogram, REGISTRY, generate_latest
import time
from typing import Callable

router = APIRouter()

@router.get("/metrics")
async def get_metrics():
    return Response(generate_latest(REGISTRY), media_type="text/plain")

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['endpoint'])

