from typing import Dict, Any, Optional
from datetime import datetime, timedelta

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.services.jwt_service import JWTService
from app.schemas.auth_schema import SignupSchema, SigninSchema, TokenSchema
from app.core.oauth.google import GoogleOAuth2Provider
from app.utils.password_utils import PasswordUtils


class AuthService:
    def __init__(
        self, 
        user_repository: UserRepository, 
        jwt_service: JWTService,
        google_oauth_provider: Optional[GoogleOAuth2Provider] = None
    ):
        self.user_repository = user_repository
        self.jwt_service = jwt_service
        self.google_oauth_provider = google_oauth_provider

    async def register(self, data: SignupSchema) -> User:
        """Register a new user."""
        # Check if email exists
        existing_user = await self.user_repository.get_user_by_email(data.email)
        if existing_user:
            raise ValueError("Email already registered")
        
        # Extra validation for password strength
        is_valid, error_message = PasswordUtils.is_strong_password(data.password)
        if not is_valid:
            raise ValueError(error_message)
            
        # Create new user
        hashed_password = PasswordUtils.hash_password(data.password)
        user_data = {
            "email": data.email,
            "name": data.name,
            "password_hash": hashed_password,
            "provider": "local",
            "is_active": True
        }
        
        user = await self.user_repository.create(user_data)
        return user

    async def login(self, data: SigninSchema) -> TokenSchema:
        """Authenticate a user and return a JWT token."""
        user = await self.user_repository.get_user_by_email(data.email)
        
        if not user:
            raise ValueError("Invalid email or password")
            
        if not user.password_hash or not PasswordUtils.verify_password(data.password, user.password_hash):
            raise ValueError("Invalid email or password")
            
        if not user.is_active:
            raise ValueError("User account is inactive")
        
        # Generate JWT token
        expires_delta = timedelta(minutes=60)  # 1 hour token
        token_data = {
            "sub": str(user.id),
            "email": user.email,
            "name": user.name
        }
        
        access_token = self.jwt_service.create_token(token_data, expires_delta)
        
        return TokenSchema(
            access_token=access_token,
            token_type="bearer",
            expires_in=expires_delta.seconds
        )

    def generate_google_auth_url(self, state: Optional[str] = None) -> str:
        """Generate Google OAuth authorization URL."""
        if not self.google_oauth_provider:
            raise ValueError("Google OAuth provider not configured")
            
        kwargs = {}
        if state:
            kwargs["state"] = state
            
        return self.google_oauth_provider.get_authorization_url(**kwargs)

    async def process_google_callback(self, code: str) -> TokenSchema:
        """Process Google OAuth callback and return JWT token."""
        if not self.google_oauth_provider:
            raise ValueError("Google OAuth provider not configured")
            
        # Exchange code for token
        token_response = await self.google_oauth_provider.get_token(code)
        
        # Get ID token to verify
        id_token = token_response.get("id_token")
        if not id_token:
            raise ValueError("No ID token received from Google")
            
        # Verify the token and get user info
        user_info = self.google_oauth_provider.verify_id_token(id_token)
        
        # Check if user exists
        user = await self.user_repository.get_user_by_email(user_info.email)
        
        if not user:
            # Create new user from Google account
            user_data = {
                "email": user_info.email,
                "name": user_info.name or user_info.email.split("@")[0],
                "provider": "google",
                "provider_user_id": user_info.user_id,
                "avatar_url": user_info.avatar_url,
                "is_active": True
            }
            user = await self.user_repository.create(user_data)
        else:
            # Update existing user's info if they logged in with Google
            if user.provider != "google":
                # Link existing account with Google
                user.provider = "google"
                user.provider_user_id = user_info.user_id
                if not user.avatar_url and user_info.avatar_url:
                    user.avatar_url = user_info.avatar_url
                await self.user_repository.update(user.id, user.__dict__)
        
        # Generate JWT token
        expires_delta = timedelta(minutes=60)
        token_data = {
            "sub": str(user.id),
            "email": user.email,
            "name": user.name
        }
        
        access_token = self.jwt_service.create_token(token_data, expires_delta)
        
        return TokenSchema(
            access_token=access_token,
            token_type="bearer",
            expires_in=expires_delta.seconds
        )