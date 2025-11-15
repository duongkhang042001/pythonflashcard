from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dependency_injector.wiring import inject, Provide
from typing import Optional

from app.containers import Container
from app.models.user import User
from app.core.exception.http_exception import UnauthorizedException

oauth2_scheme = HTTPBearer(auto_error=False)

@inject
async def user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(oauth2_scheme),
    jwt_service = Depends(Provide[Container.jwt_service]),
    user_service = Depends(Provide[Container.user_service]),
) -> User:
    """
    Authenticate user from JWT token and return the current user.
    Raises UnauthorizedException if authentication fails.
    """
    if not credentials or not credentials.credentials:
        raise UnauthorizedException(
            message="Not authenticated",
            code="NOT_AUTHENTICATED"
        )

    try:
        payload = jwt_service.verify_token(credentials.credentials)
        user_id = payload.get("sub")
        if not user_id:
            raise UnauthorizedException(
                message="Invalid token payload",
                code="INVALID_TOKEN_PAYLOAD"
            )
        user = await user_service.get_user_by_id(int(user_id))
        if not user:
            raise UnauthorizedException(
                message="User not found",
                code="USER_NOT_FOUND"
            )
        if not user.is_active:
            raise UnauthorizedException(
                message="User is inactive",
                code="USER_INACTIVE"
            )
        return user
    except ValueError as e:
        raise UnauthorizedException(
            message=str(e),
            code="INVALID_TOKEN"
        )
    except Exception:
        raise UnauthorizedException(
            message="Authentication failed",
            code="AUTHENTICATION_FAILED"
        )