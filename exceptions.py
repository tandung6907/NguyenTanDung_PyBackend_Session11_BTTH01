"""
Module đăng ký custom exception handler, đảm bảo mọi lỗi trả về đúng
envelope 6 trường thay vì định dạng lỗi mặc định của FastAPI.
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from response import build_envelope


def register_exception_handlers(app: FastAPI) -> None:
    """Gắn handler cho HTTPException và lỗi validate dữ liệu đầu vào."""

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request, exc: HTTPException):
        detail = (
            exc.detail
            if isinstance(exc.detail, dict)
            else {"message": exc.detail, "error": "Error"}
        )
        return JSONResponse(
            status_code=exc.status_code,
            content=build_envelope(
                status_code=exc.status_code,
                message=detail.get("message", "Đã xảy ra lỗi"),
                path=str(request.url.path),
                data=None,
                error=detail.get("error", "Error"),
            ),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc: RequestValidationError):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=build_envelope(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                message="Dữ liệu đầu vào không hợp lệ",
                path=str(request.url.path),
                data=None,
                error="Validation Error",
            ),
        )
