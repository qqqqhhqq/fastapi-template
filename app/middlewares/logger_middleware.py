import time
import json
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import LogManager


class RequestLoggerMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)
        self.logger = LogManager.get_logger("request")

    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        try:
            body_bytes = await request.body()
            try:
                body = json.loads(body_bytes.decode("utf-8"))
            except Exception:
                body = str(body_bytes.decode("utf-8"))
        except Exception:
            body = "<unable to read body>"

        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000

        self.logger.info(
            f"{request.method} {request.url.path} "
            f"status={response.status_code} "
            f"process_time={process_time:.2f}ms "
            f"body={body}"
        )
        return response
