"""
OAuth2 provider factory to create and manage different providers
"""
from typing import Dict, Type, Optional
from app.core.oauth.oauth import OAuth2Provider, OAuth2Config
from app.core.oauth.google import GoogleOAuth2Provider, GoogleOAuth2Config


class OAuth2Factory:
    """Factory class for creating OAuth2 provider instances"""
    
    _providers: Dict[str, Type[OAuth2Provider]] = {
        "google": GoogleOAuth2Provider
    }
    
    _configs: Dict[str, Type[OAuth2Config]] = {
        "google": GoogleOAuth2Config
    }
    
    @classmethod
    def get_provider(cls, provider_name: str, **config_kwargs) -> Optional[OAuth2Provider]:
        """
        Create and return an OAuth2 provider instance
        
        Args:
            provider_name: Name of the provider (e.g., 'google', 'facebook')
            config_kwargs: Configuration parameters for the provider
            
        Returns:
            An instance of the requested OAuth2 provider or None if not found
        """
        provider_class = cls._providers.get(provider_name.lower())
        config_class = cls._configs.get(provider_name.lower())
        
        if not provider_class or not config_class:
            return None
            
        # Create provider config and instance
        config = config_class(**config_kwargs)
        return provider_class(config)
