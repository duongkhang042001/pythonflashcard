from fastapi import APIRouter, Depends, status
from app.dependencies.authenticate import user
from fastapi.responses import JSONResponse
from dependency_injector.wiring import inject, Provide
from app.containers import Container
from app.schemas.deck_schema import (
    DeckResponse, CreateRequest, UpdateRequest, IDResponse, DeckDetailResponse
)
from typing import List
from app.resources.deck_resource import DeckResource

router = APIRouter()

@router.get('', status_code=status.HTTP_200_OK, response_model=List[DeckResponse])
@inject
async def get_all(user=Depends(user), deck_service=Depends(Provide[Container.deck_service])):
    decks = await deck_service.get_all(user) 
    return DeckResource.list(decks)

@router.get('/{id}', status_code=status.HTTP_200_OK, response_model=DeckDetailResponse)
@inject
async def show(id: int, user=Depends(user), deck_service=Depends(Provide[Container.deck_service])):
    deck = await deck_service.show(id) 
    return DeckResource.detail(deck)

@router.post('', status_code=status.HTTP_201_CREATED, response_model=IDResponse)
@inject
async def create(
    request: CreateRequest,
    user=Depends(user),
    deck_service=Depends(Provide[Container.deck_service])
):
    deck = await deck_service.create(
        user,
        name=request.name,
        description=request.description,
        link=request.link,
        style=request.style,
        limit=request.limit,
        max_word=request.max_word
    )
    return {"id": deck.id}

@router.put('/{id}', status_code=status.HTTP_204_NO_CONTENT)
@inject
async def update(
    request: UpdateRequest,
    id: int,
    user=Depends(user),
    deck_service=Depends(Provide[Container.deck_service])
):
    await deck_service.update(
        id,
        user,
        name=request.name,
        description=request.description,
        link=request.link,
        style=request.style,
        limit=request.limit,
        max_word=request.max_word
        )
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)

@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
@inject
async def delete(id: int, user=Depends(user), deck_service=Depends(Provide[Container.deck_service])):
    await deck_service.delete(id)
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)