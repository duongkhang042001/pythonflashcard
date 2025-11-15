from typing import List
from app.resources.base_resource import BaseResource
from app.schemas.deck_schema import (
    DeckResponse, DeckDetailResponse
)
from app.models.deck import Deck

class DeckResource(BaseResource):
    @staticmethod
    def list(decks: List[Deck]) -> List[DeckResponse]:
        responses = []
        for deck in decks:
            card_count = len(deck.cards) if hasattr(deck, "cards") and deck.cards else 0
            responses.append(DeckResponse(
                id=deck.id,
                name=deck.name,
                description=deck.description,
                link=deck.link,
                style=deck.style,
                limit=deck.limit,
                max_word=deck.max_word,
                created_at=deck.created_at,
                card_count=card_count
            ))
        return responses

    @staticmethod
    def detail(deck: Deck) -> DeckDetailResponse:
        return DeckResource.format_response(deck, DeckDetailResponse)
