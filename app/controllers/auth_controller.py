from fastapi import APIRouter, Depends, HTTPException, status, Response
from dependency_injector.wiring import inject, Provide
from typing import Dict, Any

from app.containers import Container
from app.schemas.auth_schema import (
    SignupSchema, SigninSchema, GoogleCallbackSchema, OAuthSigninResponseSchema,
    SignupResponseSchema, SigninResponseSchema, GoogleSigninResponseSchema
)
from app.services.auth_service import AuthService
from app.core.exception.http_exception import UnauthorizedException, BadRequestException

router = APIRouter()


@router.post("/sign-up", response_model=SignupResponseSchema, status_code=status.HTTP_201_CREATED)
@inject
async def signup(
    data: SignupSchema,
    response: Response,
    auth_service: AuthService = Depends(Provide[Container.auth_service])
):
    """Sign up a new user"""
    try:
        user = await auth_service.register(data)
        # Generate login token after successful registration
        token_data = {
            "sub": str(user.id),
            "email": user.email,
            "name": user.name
        }
        token = auth_service.jwt_service.create_token(token_data)
        
        # Set token in cookie (optional, for web clients)
        response.set_cookie(
            key="access_token",
            value=f"Bearer {token}",
            httponly=True,
            max_age=1800,
            expires=1800,
            samesite="lax",
            secure=False  # Set to True in production with HTTPS
        )
        
        return {
            "success": True,
            "message": "Sign up successful",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name
            },
            "token": token
        }
    except ValueError as e:
        raise BadRequestException(
            message=str(e),
            code="SIGNUP_FAILED"
        )


@router.post("/sign-in", response_model=SigninResponseSchema)
@inject
async def signin(
    data: SigninSchema,
    response: Response,
    auth_service: AuthService = Depends(Provide[Container.auth_service])
):
    """Sign in a user and return access token with user details"""
    try:
        token_data = await auth_service.login(data)
        
        # Fetch user information
        user = await auth_service.user_repository.get_user_by_email(data.email)
        
        # Set token in cookie (optional, for web clients)
        response.set_cookie(
            key="access_token",
            value=f"Bearer {token_data.access_token}",
            httponly=True,
            max_age=1800,
            expires=1800,
            samesite="lax",
            secure=False  # Set to True in production with HTTPS
        )
        
        return {
            "success": True,
            "message": "Sign in successful",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "avatar_url": user.avatar_url
            },
            "token": token_data.access_token,
            "token_type": token_data.token_type,
            "expires_in": token_data.expires_in
        }
    except ValueError as e:
        raise UnauthorizedException(
            message=str(e),
            code="SIGNIN_FAILED"
        )


@router.get("/google/sign-in", response_model=OAuthSigninResponseSchema)
@inject
async def google_signin(
    auth_service: AuthService = Depends(Provide[Container.auth_service])
):
    """Generate a Google OAuth2 authentication URL for sign in"""
    try:
        auth_url = auth_service.generate_google_auth_url()
        return OAuthSigninResponseSchema(authorization_url=auth_url)
    except ValueError as e:
        raise BadRequestException(
            message=str(e),
            code="GOOGLE_AUTH_ERROR"
        )


@router.post("/google/callback", response_model=GoogleSigninResponseSchema)
@inject
async def google_callback(
    data: GoogleCallbackSchema,
    response: Response,
    auth_service: AuthService = Depends(Provide[Container.auth_service])
):
    """Handle Google OAuth2 callback and authenticate user"""
    try:
        token_data = await auth_service.process_google_callback(data.code)
        
        # Extract user ID from token and get user data
        user_id = auth_service.jwt_service.verify_token(token_data.access_token).get("sub")
        user = await auth_service.user_repository.get_by_id(int(user_id))
        
        # Set token in cookie (optional, for web clients)
        response.set_cookie(
            key="access_token",
            value=f"Bearer {token_data.access_token}",
            httponly=True,
            max_age=1800,
            expires=1800,
            samesite="lax",
            secure=False  # Set to True in production with HTTPS
        )
        
        return {
            "success": True,
            "message": "Google sign in successful",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "avatar_url": user.avatar_url
            },
            "token": token_data.access_token,
            "token_type": token_data.token_type,
            "expires_in": token_data.expires_in
        }
    except ValueError as e:
        raise UnauthorizedException(
            message=str(e),
            code="GOOGLE_SIGNIN_ERROR"
        )