"""
VaultX Request Logging Middleware
"""

import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logging import vault_logger


class RequestLoggerMiddleware(BaseHTTPMiddleware):
    """
    Logs every incoming request and outgoing response.
    """

    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        response = await call_next(request)

        process_time = round((time.perf_counter() - start_time) * 1000, 2)

        client_ip = (
            request.client.host
            if request.client
            else "Unknown"
        )

        vault_logger.info(
            f"{request.method} "
            f"{request.url.path} "
            f"| {response.status_code} "
            f"| {process_time} ms "
            f"| {client_ip}"
        )

        response.headers["X-Process-Time"] = str(process_time)

        return response