from typing import Optional
from pydantic import BaseModel, Field, validator
import re

from app.utils.password_utils import PasswordUtils

# Using email-validator through pydantic[email]
class EmailStr(str):
    @classmethod
    def __get_validators__(cls):
        from email_validator import validate_email, EmailNotValidError
        def validate_email_str(v):
            try:
                validate_email(v)
                return v
            except EmailNotValidError:
                raise ValueError('Invalid email address')
        yield validate_email_str


class SignupSchema(BaseModel):
    email: EmailStr
    name: str = Field(..., min_length=2, max_length=100)
    password: str = Field(..., min_length=8)
    
    @validator('password')
    def password_must_be_strong(cls, v):
        """Validate that password is strong enough using PasswordUtils"""
        is_valid, error_message = PasswordUtils.is_strong_password(v)
        if not is_valid:
            raise ValueError(error_message)
        return v


class SigninSchema(BaseModel):
    email: EmailStr
    password: str


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
    expires_in: int


class TokenPayloadSchema(BaseModel):
    sub: str  # User ID
    exp: int  # Expiration timestamp
    iat: Optional[int] = None  # Issued at timestamp
    name: Optional[str] = None
    email: Optional[str] = None


class OAuthSigninResponseSchema(BaseModel):
    authorization_url: str


class GoogleCallbackSchema(BaseModel):
    code: str
    state: Optional[str] = None


class OAuthUserInfoSchema(BaseModel):
    id: str
    email: str
    name: Optional[str] = None
    avatar_url: Optional[str] = None


class UserResponseSchema(BaseModel):
    id: int
    email: str
    name: str
    avatar_url: Optional[str] = None


class SignupResponseSchema(BaseModel):
    success: bool
    message: str
    user: UserResponseSchema
    token: str
    
    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "message": "Sign up successful",
                "user": {
                    "id": 1,
                    "email": "user@example.com",
                    "name": "John Doe",
                    "avatar_url": None
                },
                "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
            }
        }


class SigninResponseSchema(BaseModel):
    success: bool
    message: str
    user: UserResponseSchema
    token: str
    token_type: str
    expires_in: int
    
    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "message": "Sign in successful",
                "user": {
                    "id": 1,
                    "email": "user@example.com",
                    "name": "John Doe",
                    "avatar_url": "https://example.com/avatar.jpg"
                },
                "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "expires_in": 3600
            }
        }


class GoogleSigninResponseSchema(BaseModel):
    success: bool
    message: str
    user: UserResponseSchema
    token: str
    token_type: str
    expires_in: int
    
    class Config:
        schema_extra = {
            "example": {
                "success": True,
                "message": "Google sign in successful",
                "user": {
                    "id": 1,
                    "email": "user@gmail.com",
                    "name": "John Doe",
                    "avatar_url": "https://lh3.googleusercontent.com/a/photo.jpg"
                },
                "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "expires_in": 3600
            }
        }


class UserProfileResponse(BaseModel):
    id: int
    email: str
    name: str
    avatar_url: Optional[str] = None
    provider: Optional[str] = None
    is_active: bool = True
    created_at: Optional[str] = None
    
    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "email": "user@example.com",
                "name": "John Doe",
                "avatar_url": "https://example.com/avatar.jpg",
                "provider": "local",
                "is_active": True,
                "created_at": "2023-06-10T12:00:00"
            }
        }