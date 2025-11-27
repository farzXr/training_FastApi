from fastapi import FastAPI
from endpoints import router
from endpoints.metrics import router as metrics_router, REQUEST_COUNT, REQUEST_DURATION
from config import config_logger
import uvicorn
import random
from fastapi import Request
from typing import Callable
import time

app = FastAPI()
logger = config_logger("main.log")


# Middleware ДО роутеров
@app.middleware("http")
async def middleware(request: Request, call_next: Callable):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time

    REQUEST_DURATION.labels(endpoint=request.url.path).observe(duration)
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        status=response.status_code
    ).inc()

    logger.info("HTTP request", extra={
        "method": request.method,
        "endpoint": request.url.path,
        "status": response.status_code,
        "duration": duration,
        "user_agent": request.headers.get("user-agent", ""),
    })
    return response


# Затем роутеры
app.include_router(router)
app.include_router(metrics_router)


@app.get("/")
def read_root():
    logger.info("Homepage accessed")
    return {"message": "Hello World"}


@app.get("/error-test")
def error_test():
    try:
        if random.random() > 2:
            raise ValueError("Random error for testing")
        return {"status": "ok"}
    except Exception as e:
        logger.error("Error in error-test endpoint", extra={
            'error': str(e),
            'endpoint': '/error-test'
        })
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=80, reload=True)