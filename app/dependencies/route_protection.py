from fastapi import Depends, Request
from dependency_injector.wiring import Provide
from typing import Optional

from app.containers import Container
from app.dependencies.authenticate import user
from app.models.user import User
from app.core.exception.http_exception import UnauthorizedException

class ProtectedRoute:
    """
    Middleware class for protecting routes that require authentication.
    """
    def __init__(self):
        pass

    def __call__(self):
        """
        Return the verify_authentication method as a dependency
        """
        return self.verify_authentication

    async def verify_authentication(
        self, 
        current_user: User = Depends(user)
    ) -> User:
        """
        Verify that user is authenticated, otherwise raise an UnauthorizedException.
        """
        if not current_user:
            raise UnauthorizedException(
                message="Authentication required for this resource",
                code="AUTHENTICATION_REQUIRED"
            )
        return current_user

# Singleton instances to be used as dependencies
require_auth = ProtectedRoute()

class OptionalAuthentication:
    """
    Middleware for routes that can work with or without authentication.
    Returns the user if authenticated, or None if not.
    """
    def __init__(self):
        pass
        
    def __call__(self):
        """
        Return the get_optional_user method as a dependency
        """
        return self.get_optional_user
        
    async def get_optional_user(
        self,
        request: Request,
        jwt_service = Depends(Provide[Container.jwt_service]),
        user_service = Depends(Provide[Container.user_service])
    ) -> Optional[User]:
        """
        Get the current user if authenticated, otherwise return None.
        """
        auth_header = request.headers.get("Authorization")
        
        if not auth_header:
            return None
            
        try:
            # Extract token from Authorization header
            scheme, token = auth_header.split()
            if scheme.lower() != "bearer":
                return None
                
            # Verify token and get user
            payload = jwt_service.verify_token(token)
            user_id = payload.get("sub")
            if not user_id:
                return None
                
            user = await user_service.get_user_by_id(int(user_id))
            if not user or not user.is_active:
                return None
                
            return user
        except (ValueError, Exception):
            return None

# Instance for optional authentication
optional_auth = OptionalAuthentication()
