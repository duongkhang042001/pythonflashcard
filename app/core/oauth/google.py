"""
Google OAuth2 provider implementation
"""
from typing import Dict, Any, Optional
import urllib.parse
from authlib.integrations.httpx_client import AsyncOAuth2Client
from google.oauth2 import id_token
from google.auth.transport import requests
from app.core.oauth.oauth import OAuth2Provider, OAuth2Config, OAuth2Result


class GoogleOAuth2Config(OAuth2Config):
    """Google OAuth2 configuration"""
    authorization_endpoint: str = "https://accounts.google.com/o/oauth2/auth"
    token_endpoint: str = "https://oauth2.googleapis.com/token"
    userinfo_endpoint: str = "https://www.googleapis.com/oauth2/v3/userinfo"
    scope: str = "email profile openid"


class GoogleOAuth2Provider(OAuth2Provider):
    """Google OAuth2 provider implementation"""
    
    def __init__(self, config: GoogleOAuth2Config):
        super().__init__(config)
        self.config: GoogleOAuth2Config = config
    
    def get_authorization_url(self, **kwargs) -> str:
        """Generate Google authorization URL"""
        params = {
            'client_id': self.config.client_id,
            'redirect_uri': self.config.redirect_uri,
            'response_type': 'code',
            'scope': self.config.scope,
            'access_type': 'offline',
            'prompt': 'consent',
            'include_granted_scopes': 'true',
        }
        
        # Add any additional parameters
        params.update(kwargs)
        
        # Build the authorization URL
        auth_url = f"{self.config.authorization_endpoint}?{urllib.parse.urlencode(params)}"
        return auth_url
    
    async def get_token(self, code: str, **kwargs) -> Dict[str, Any]:
        """Exchange authorization code for tokens"""
        try:
            async with AsyncOAuth2Client(
                client_id=self.config.client_id,
                client_secret=self.config.client_secret,
                token_endpoint=self.config.token_endpoint
            ) as client:
                # Make sure there are no additional URL encodings
                clean_code = urllib.parse.unquote(code)
                
                token_response = await client.fetch_token(
                    self.config.token_endpoint,
                    code=clean_code,
                    redirect_uri=self.config.redirect_uri,
                    **kwargs
                )
                return token_response
        except Exception as e:
            print(f"Token exchange error: {str(e)}")
            print(f"Code (first 10 chars): {code[:10]}...")
            print(f"Redirect URI: {self.config.redirect_uri}")
            raise ValueError(f"Failed to exchange authorization code: {str(e)}")
    
    async def get_user_info(self, token: str) -> Dict[str, Any]:
        """Get user info from token response"""
        async with AsyncOAuth2Client(
            client_id=self.config.client_id,
            token={"access_token": token, "token_type": "Bearer"}
        ) as client:
            resp = await client.get(self.config.userinfo_endpoint)
            user_info = resp.json()
            return user_info
    
    def verify_id_token(self, id_token_str: str) -> OAuth2Result:
        """Verify the ID token from Google"""
        try:
            # Verify token
            idinfo = id_token.verify_oauth2_token(
                id_token_str, 
                requests.Request(),
                self.config.client_id
            )
            
            # Check if email is verified
            email_verified = idinfo.get('email_verified', False)
            
            if not email_verified:
                raise ValueError("Email not verified by Google")
                
            # Return a standardized result
            return OAuth2Result(
                email=idinfo['email'],
                name=idinfo.get('name'),
                user_id=idinfo['sub'],
                avatar_url=idinfo.get('picture'),
                verified=email_verified,
                raw_data=idinfo
            )
            
        except ValueError as e:
            raise ValueError(f"Invalid ID token: {str(e)}")
