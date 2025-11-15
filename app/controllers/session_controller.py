from fastapi import APIRouter, Depends, status
from app.dependencies.authenticate import user
from fastapi.responses import JSONResponse
from dependency_injector.wiring import inject, Provide
from app.containers import Container
from app.schemas.session_schema import (
    CreateRequest, SessionDetailResponse, UpdateRequest, SessionCreateResponse
)
from typing import List
from app.resources.session_resource import SessionResource

router = APIRouter()

@router.get('/{id}', status_code=status.HTTP_200_OK, response_model=SessionDetailResponse)
@inject
async def show(id: int, user=Depends(user), session_service=Depends(Provide[Container.session_service])):
    session = await session_service.show(id) 
    return SessionResource.detail(session)

@router.post('', status_code=status.HTTP_201_CREATED, response_model=SessionCreateResponse)
@inject
async def create(
    request: CreateRequest,
    user=Depends(user),
    session_service=Depends(Provide[Container.session_service])
):
    first_review = await session_service.create(
        user,
        deck_id=request.deck_id
    )
    return SessionResource.createData(first_review)

@router.put('/{id}/card-reviews/{idCardReview}', status_code=status.HTTP_201_CREATED)
@inject
async def update(
    request: UpdateRequest,
    id: int,
    idCardReview: int,
    user=Depends(user),
    card_review_service=Depends(Provide[Container.card_review_service])
):
    first_review = await card_review_service.updateLevel(
        idCardReview,
        level = request.level
    )
    return JSONResponse(status_code=200, content={"message": "Updated successfully"})
