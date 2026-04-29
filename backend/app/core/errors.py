from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse


def build_problem_detail(
    *,
    request: Request,
    status_code: int,
    title: str,
    detail: str,
    code: str,
    type: str = "about:blank",
    field: str | None = None,
) -> JSONResponse:
    payload: dict[str, Any] = {
        "type": type,
        "title": title,
        "status": status_code,
        "detail": detail,
        "instance": str(request.url.path),
        "code": code,
    }
    if field:
        payload["field"] = field
    return JSONResponse(status_code=status_code, content=payload)
