from typing import List
from app.models.user import User
from app.resources.base_resource import BaseResource
from app.schemas.auth_schema import UserProfileResponse


class UserResource(BaseResource):
    @staticmethod
    def profile(user: User) -> UserProfileResponse:
        return UserResource.format_response(user, UserProfileResponse)
