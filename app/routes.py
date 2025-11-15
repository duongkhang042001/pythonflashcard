from fastapi import FastAPI, Depends

from app.controllers import auth_controller, card_controller, deck_controller, tag_controller, user_controller, session_controller
from app.dependencies.route_protection import require_auth

def configure_routes(app: FastAPI):
    """
    Initializes the FastAPI application with the necessary routes and dependencies.
    This function is responsible for setting up the routing configuration for the application.
    
    Route protection middleware:
    - require_auth: Basic authentication check for private routes
    
    Usage examples:
    - Apply to entire router: dependencies=[Depends(require_auth())]
    """ 

    app.include_router(auth_controller.router, prefix="/api/auth", tags=["Auth"])
    
    app.include_router(
        card_controller.router, 
        prefix="/api/cards", 
        tags=["Card"],
        dependencies=[Depends(require_auth())]
    )
    app.include_router(
        deck_controller.router, 
        prefix="/api/decks", 
        tags=["Decks"],
        dependencies=[Depends(require_auth())]
    )
    app.include_router(
        tag_controller.router, 
        prefix="/api/tags", 
        tags=["Tags"],
        dependencies=[Depends(require_auth())]
    )
    app.include_router(
        user_controller.router, 
        prefix="/api/users", 
        tags=["Users"],
        dependencies=[Depends(require_auth())]  
    )
    app.include_router(
        session_controller.router, 
        prefix="/api/sessions", 
        tags=["Sessions"],
        dependencies=[Depends(require_auth())]
    )
