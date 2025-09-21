

from fastapi import status
from typing import Any
from datetime import datetime


def success_response(message: str, data: dict[str, Any]) -> dict[str, Any]:

    return {
            "status_code": status.HTTP_200_OK,
            "message": message,
            "data": data
            }

def format_time(timestamp: int, tz_offset: int = 0) -> str:
    return datetime.utcfromtimestamp(timestamp + tz_offset).strftime("%H: %M: %S")
