from main import app
from fastapi import Request, Response
from prometheus_client import Counter, Histogram
import logging

logger = config_logger("app.log")

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['endpoint'])

@app.middleware("http")
async def middleware(request: Request, call_next: Callable):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    REQUEST_DURATION.labels(endpoint=request.url.path).observe(duration)
    REQUEST_COUNT.labels(endpoint=request.url.path, method=request.method, status=response.status_code).inc()

    logger.info("HTTP request", extra={
        "method": request.method,
        "endpoint": request.url.path,
        "status": response.status_code,
        "duration": duration,
        "user_agent": request.headers.get("user-agent", ""),
    })

    return response
