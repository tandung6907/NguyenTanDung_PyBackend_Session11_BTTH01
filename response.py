"""
Module chuẩn hóa cấu trúc phản hồi JSON 6 trường: statusCode, message,
error, data, path, timestamp.
"""
from datetime import datetime, timezone
from typing import Any, Optional


def build_envelope(
    status_code: int,
    message: str,
    path: str,
    data: Optional[Any] = None,
    error: Optional[str] = None,
) -> dict:
    """Đóng gói phản hồi JSON theo cấu trúc thống nhất 6 trường."""
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
