from typing import List
from app.resources.base_resource import BaseResource
from app.schemas.tag_schema import (
    TagResponse
)
from app.models.tag import Tag

class TagResource(BaseResource):
    @staticmethod
    def list(decks: List[Tag]) -> List[TagResponse]:
        return TagResource.format_response_list(decks, TagResponse)
