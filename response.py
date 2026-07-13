from typing import Any

from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

from models import Student
from schemas import ApiResponse, StudentResponse


def success_response(
    status_code: int,
    message: str,
    data: Any
):
    if isinstance(data, Student):
        data = StudentResponse.model_validate(data)

    elif isinstance(data, list):
        data = [
            StudentResponse.model_validate(item)
            if isinstance(item, Student)
            else item
            for item in data
        ]

    return ApiResponse(
        status_code=status_code,
        error=None,
        message=message,
        data=data
    )


def error_response(
    status_code: int,
    message: str
):
    raise HTTPException(
        status_code=status_code,
        detail=message
    )


async def http_exception_handler(
    request: Request,
    exc: HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content=ApiResponse(
            status_code=exc.status_code,
            error="HTTP Error",
            message=exc.detail,
            data=None
        ).model_dump()
    )
