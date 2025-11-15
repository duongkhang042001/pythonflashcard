import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.security import HTTPBearer
from fastapi.openapi.utils import get_openapi
from pydantic import ValidationError

from app.containers import Container
from app.routes import configure_routes
from app.core.exception import (
    AppException, 
    app_exception_handler,
    validation_exception_handler, 
    pydantic_validation_exception_handler,
    global_exception_handler
)

def start_app() -> FastAPI:
    container = Container()
    app = FastAPI(title="FlashCard Application", version="0.0.1")
    app.container = container

    # Enable CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    configure_routes(app)

    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(ValidationError, pydantic_validation_exception_handler)
    app.add_exception_handler(Exception, global_exception_handler)

    return app

app = start_app()

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
