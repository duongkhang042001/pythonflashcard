from typing import List
from app.resources.base_resource import BaseResource
from app.schemas.session_schema import (
    SessionDetailResponse, SessionCreateResponse
)
from app.models.session import Session

class SessionResource(BaseResource):
    @staticmethod
    def detail(session: Session) -> SessionDetailResponse:
        return SessionResource.format_response(session, SessionDetailResponse)
    
    @staticmethod
    def createData(session: Session) -> SessionCreateResponse:
        return SessionResource.format_response(session, SessionCreateResponse)
