from fastapi import APIRouter, Depends, status, HTTPException
from dependency_injector.wiring import inject, Provide
from app.dependencies.authenticate import user
from app.containers import Container
from app.schemas.card_schema import CardResponse, CardCreate, CardUpdate
from typing import List

router = APIRouter()

@router.get('', status_code=status.HTTP_200_OK, response_model=List[CardResponse])
@inject
async def get_all_cards(user=Depends(user), card_service=Depends(Provide[Container.card_service])):
    """Lấy danh sách tất cả cards"""
    return await card_service.get_all_by_user_id(user)

@router.post('', status_code=status.HTTP_201_CREATED, response_model=CardResponse)
@inject
async def create_card(card_data: CardCreate, user=Depends(user), card_service=Depends(Provide[Container.card_service])):
    """Tạo card mới"""
    return await card_service.create(card_data)

@router.delete('/{card_id}', status_code=status.HTTP_204_NO_CONTENT)
@inject
async def delete_card(card_id: int, user=Depends(user), card_service=Depends(Provide[Container.card_service])):
    """Xóa card theo ID"""
    success = await card_service.delete(card_id)
    if not success:
        raise HTTPException(status_code=404, detail="Card không tồn tại")

@router.get('/{card_id}', status_code=status.HTTP_200_OK, response_model=CardResponse)
@inject
async def get_card_by_id(card_id: int, user=Depends(user), card_service=Depends(Provide[Container.card_service])):
    """Lấy chi tiết card theo ID"""
    card = await card_service.get_by_id(card_id)
    if not card:
        raise HTTPException(status_code=404, detail="Card không tồn tại")
    return card

@router.put('/{card_id}', status_code=status.HTTP_200_OK, response_model=CardResponse)
@inject
async def update_card(card_id: int, card_data: CardUpdate, user=Depends(user), card_service=Depends(Provide[Container.card_service])):
    """Cập nhật card theo ID"""
    updated_card = await card_service.update(card_id, card_data)
    if not updated_card:
        raise HTTPException(status_code=404, detail="Card không tồn tại")
    return updated_card 