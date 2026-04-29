from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.errors import build_problem_detail
from app.core.rate_limit import limiter


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="Food Store API", version="0.1.0")

    app.state.limiter = limiter
    app.add_middleware(SlowAPIMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix="/api/v1")

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        return build_problem_detail(
            request=request,
            status_code=422,
            title="Validation Error",
            detail="Invalid request data",
            code="VALIDATION_ERROR",
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request, exc: HTTPException
    ) -> JSONResponse:
        return build_problem_detail(
            request=request,
            status_code=exc.status_code,
            title="HTTP Error",
            detail=str(exc.detail),
            code="HTTP_ERROR",
        )

    @app.exception_handler(RateLimitExceeded)
    async def rate_limit_handler(request: Request, exc: RateLimitExceeded) -> JSONResponse:
        return build_problem_detail(
            request=request,
            status_code=429,
            title="Too Many Requests",
            detail="Rate limit exceeded",
            code="RATE_LIMIT_EXCEEDED",
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        return build_problem_detail(
            request=request,
            status_code=500,
            title="Internal Server Error",
            detail="Unexpected error",
            code="UNEXPECTED_ERROR",
        )

    return app


app = create_app()
