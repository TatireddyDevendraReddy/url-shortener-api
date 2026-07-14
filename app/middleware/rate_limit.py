from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from app.database import cache

LIMIT = 30
WINDOW = 60  # seconds


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        ip = request.client.host if request.client else "unknown"
        key = f"rl:{ip}"

        try:
            hits = cache.incr(key)
            if hits == 1:
                cache.expire(key, WINDOW)
            if hits > LIMIT:
                return JSONResponse({"detail": "Too many requests"}, status_code=429)
        except Exception:
            # if Redis goes down, don't take the whole app with it
            pass

        return await call_next(request)
