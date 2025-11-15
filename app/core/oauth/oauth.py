"""
Base OAuth2 module for handling authentication with various providers.
"""
from abc import ABC, abstractmethod
from typing import Dict, Optional, Any
import urllib.parse
from authlib.integrations.httpx_client import AsyncOAuth2Client
from pydantic import BaseModel


class OAuth2Config(BaseModel):
    """Base configuration for OAuth2 providers"""
    client_id: str
    client_secret: str
    redirect_uri: str
    scope: str = "email profile"
    

class OAuth2Provider(ABC):
    """Base OAuth2 provider class"""
    
    def __init__(self, config: OAuth2Config):
        self.config = config
    
    @abstractmethod
    def get_authorization_url(self, **kwargs) -> str:
        """Generate the authorization URL for the OAuth2 flow"""
        pass
    
    @abstractmethod
    async def get_token(self, code: str, **kwargs) -> Dict[str, Any]:
        """Exchange the authorization code for an access token"""
        pass
    
    @abstractmethod
    async def get_user_info(self, token: str) -> Dict[str, Any]:
        """Get user information using the access token"""
        pass


class OAuth2Result(BaseModel):
    """Result model for OAuth2 authentication"""
    email: str
    name: Optional[str] = None
    user_id: str  # Provider-specific user ID
    avatar_url: Optional[str] = None
    verified: bool = False
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    token_type: Optional[str] = None
    expires_at: Optional[int] = None
    raw_data: Dict[str, Any] = {}
