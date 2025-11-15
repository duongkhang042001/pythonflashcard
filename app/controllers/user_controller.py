from app.dependencies.authenticate import user
from app.resources.user_resource import UserResource
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from dependency_injector.wiring import inject, Provide
from app.containers import Container

router = APIRouter()

@router.get('/me')
@inject
async def me(user=Depends(user),user_service=Depends(Provide[Container.user_service])):
    return UserResource.profile(user)

@router.put('')
@inject
async def update(user=Depends(user),user_service=Depends(Provide[Container.user_service])):
    return JSONResponse(status_code=status.HTTP_204_NO_CONTENT, content=None)