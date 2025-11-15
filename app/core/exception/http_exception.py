from fastapi import HTTPException, status
from typing import Any, Dict, Optional


class AppException(HTTPException):
    def __init__(
        self,
        status_code: int,
        message: str,
        code: str = None,
        details: Any = None
    ):
        super().__init__(status_code=status_code, detail=self._build_detail(message, code, details))
        self.message = message
        self.code = code
        self.details = details

    def _build_detail(self, message: str, code: str = None, details: Any = None) -> Dict[str, Any]:
        detail = {"message": message}
        if code:
            detail["code"] = code
        if details:
            detail["details"] = details
        return detail


class BadRequestException(AppException):
    def __init__(self, message: str = "Bad request", code: str = None, details: Any = None):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, message=message, code=code, details=details)


class UnauthorizedException(AppException):
    def __init__(self, message: str = "Unauthorized", code: str = None, details: Any = None):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, message=message, code=code, details=details)


class ForbiddenException(AppException):
    def __init__(self, message: str = "Forbidden", code: str = None, details: Any = None):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, message=message, code=code, details=details)


class NotFoundException(AppException):
    def __init__(self, message: str = "Not found", code: str = None, details: Any = None):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, message=message, code=code, details=details)


class ConflictException(AppException):
    def __init__(self, message: str = "Conflict", code: str = None, details: Any = None):
        super().__init__(status_code=status.HTTP_409_CONFLICT, message=message, code=code, details=details)


class ValidationException(AppException):
    def __init__(self, message: str = "Validation error", code: str = None, details: Any = None):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            message=message,
            code=code,
            details=details
        )
