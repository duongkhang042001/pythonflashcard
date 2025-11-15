from typing import Optional
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """
    Application configuration settings loaded from environment variables or a .env file.
    """
    APP_ENV: str
    DATABASE_URL: str
    SECRET_KEY: str = "your-secret-key-here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # JWT config
    JWT_SECRET_KEY: str = Field(..., env="JWT_SECRET_KEY")
    JWT_ALGORITHM: str = Field("HS256", env="JWT_ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(60, env="ACCESS_TOKEN_EXPIRE_MINUTES")

    # OAuth config
    GOOGLE_CLIENT_ID: Optional[str] = Field(None, env="GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET: Optional[str] = Field(None, env="GOOGLE_CLIENT_SECRET")
    GOOGLE_REDIRECT_URI: Optional[str] = Field(None, env="GOOGLE_REDIRECT_URI")
    FRONTEND_URL: Optional[str] = Field("http://localhost:5173", env="FRONTEND_URL")

    @property
    def google_oauth_config(self) -> dict:
        """Return Google OAuth2 configuration as a dictionary"""
        return {
            "client_id": self.GOOGLE_CLIENT_ID,
            "client_secret": self.GOOGLE_CLIENT_SECRET,
            "redirect_uri": self.GOOGLE_REDIRECT_URI
        }

    class Config:
        env_file = ".env"

settings = Settings()
