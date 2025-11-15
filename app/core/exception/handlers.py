from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError

from app.core.exception.http_exception import AppException


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    """Handle custom app exceptions"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.message, "code": exc.code, "details": exc.details}
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Handle request validation errors"""
    errors = []
    for error in exc.errors():
        error_msg = {
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"],
        }
        errors.append(error_msg)
    
    return JSONResponse(
        status_code=422,
        content={"message": "Validation error", "code": "VALIDATION_ERROR", "details": errors}
    )


async def pydantic_validation_exception_handler(request: Request, exc: ValidationError) -> JSONResponse:
    """Handle Pydantic validation errors"""
    errors = []
    for error in exc.errors():
        error_msg = {
            "loc": error["loc"],
            "msg": error["msg"],
            "type": error["type"],
        }
        errors.append(error_msg)
    
    return JSONResponse(
        status_code=422,
        content={"message": "Validation error", "code": "VALIDATION_ERROR", "details": errors}
    )


async def global_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle all other exceptions"""
    return JSONResponse(
        status_code=500,
        content={"message": "Internal server error", "details": str(exc)}
    )
