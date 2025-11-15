from dependency_injector import containers, providers

from app.core.config.setting import Settings
from app.core.db.database import DatabaseSessionManager

from app.repositories.card_repository import CardRepository
from app.repositories.card_review_repository import CardReviewRepository
from app.repositories.deck_repository import DeckRepository
from app.repositories.user_repository import UserRepository
from app.repositories.tag_repository import TagRepository
from app.repositories.session_repository import SessionRepository
from app.repositories.user_repository import UserRepository

from app.services.card_service import CardService
from app.services.card_review_service import CardReviewService
from app.services.jwt_service import JWTService
from app.services.user_service import UserService
from app.services.auth_service import AuthService
from app.services.deck_service import DeckService
from app.services.tag_service import TagService
from app.services.session_service import SessionService

from app.core.oauth.factory import OAuth2Factory


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        packages=["app.controllers","app.routes","app.dependencies"]
    )
    
    config = providers.Singleton(Settings)
    
     # Register OAuth providers
    google_oauth_provider = providers.Factory(
        OAuth2Factory.get_provider,
        provider_name="google",
        client_id=config.provided.GOOGLE_CLIENT_ID,
        client_secret=config.provided.GOOGLE_CLIENT_SECRET,
        redirect_uri=config.provided.GOOGLE_REDIRECT_URI
    )
    
    # Initialize database session manager
    db = providers.Singleton(
        DatabaseSessionManager,
        db_url=config.provided.DATABASE_URL,
        environment=config.provided.APP_ENV,
    )
        
    # Session factory for database access
    db_session = providers.Resource(db.provided.session)
    
    # Register Repository
    user_repo = providers.Singleton(UserRepository, session=db_session)
    card_repo = providers.Singleton(CardRepository, session=db_session)
    card_review_repo = providers.Singleton(CardReviewRepository, session=db_session)
    deck_repo = providers.Singleton(DeckRepository, session=db_session)
    tag_repo = providers.Singleton(TagRepository, session=db_session)
    session_repo = providers.Singleton(SessionRepository, session=db_session)
    
    # Register Services
    jwt_service = providers.Singleton(JWTService, secret_key=config.provided.JWT_SECRET_KEY, algorithm=config.provided.JWT_ALGORITHM, expire_minutes=config.provided.ACCESS_TOKEN_EXPIRE_MINUTES )
    user_service = providers.Singleton(UserService, user_repository=user_repo)
    auth_service = providers.Singleton(
        AuthService, 
        user_repository=user_repo, 
        jwt_service=jwt_service,
        google_oauth_provider=google_oauth_provider
    )
    card_service = providers.Singleton(CardService, card_repository=card_repo)
    card_review_service = providers.Singleton(CardReviewService, card_review_repository=card_review_repo)
    deck_service = providers.Singleton(DeckService, deck_repository=deck_repo)
    tag_service = providers.Singleton(TagService, tag_repository=tag_repo)
    session_service = providers.Singleton(SessionService, session_repository=session_repo)
    
    
