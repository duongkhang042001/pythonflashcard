from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from app.dependencies.authenticate import user
from dependency_injector.wiring import inject, Provide
from app.containers import Container
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.schemas.tag_schema import (
    ErrorResponse,
    TagNotFoundError,
    TagResponse,
    TagCreateRequest,
    TagUpdateRequest)
from typing import List
from app.resources.tag_resource import TagResource

import logging
logger = logging.getLogger(__name__)


router = APIRouter()

################## GET ALL TAG
@router.get('',status_code=status.HTTP_200_OK,response_model=List[TagResponse],
        responses={
            500: {"model": ErrorResponse, "description": "Internal Server Error"}
        })
@inject
async def get_all(
    user=Depends(user),
    tag_service=Depends(Provide[Container.tag_service])
):
    """
    Get all tags (simple version without pagination)
    """
    try:
        logger.info("Getting all tags (simple)")
        tags = await tag_service.get_all()
        tags_data = TagResource.list(tags)
        logger.info(f"Successfully retrieved {len(tags_data)} tags")
        # Convert Pydantic objects to dict
        serializable_data = [tag.dict() for tag in tags_data]
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content=serializable_data
        )
    except SQLAlchemyError as e:
        logger.error(f"Database error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Database error occurred", "error_code": "DATABASE_ERROR"}
        )
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An unexpected error occurred", "error_code": "UNKNOWN_ERROR"}
        )

################## CREATE TAG
@router.post('', status_code=status.HTTP_201_CREATED,
            response_model=TagCreateRequest,
            responses={
                400: {"model": ErrorResponse, "description": "Bad Request"},
                409: {"model": ErrorResponse, "description": "Conflict - Tag already exists"},
                422: {"model": ErrorResponse, "description": "Validation Error"},})
@inject
async def create(
    request: TagCreateRequest,
    user=Depends(user),
    tag_service=Depends(Provide[Container.tag_service])
):
    try:
        # Input validation
        if not request.name or not request.name.strip():
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "Tag name cannot be empty", "error_code": "EMPTY_NAME"}
            )

        # Check name length
        if len(request.name.strip()) > 100:  # Assuming max length is 100
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "Tag name too long (max 100 characters)", "error_code": "NAME_TOO_LONG"}
            )

        # Create tag
        created_tag = await tag_service.create(name=request.name.strip())
         # Nếu service trả về Tag object, convert thành dict
        if hasattr(created_tag, '__dict__'):
            tag_dict = created_tag.__dict__.copy()
            # Remove SQLAlchemy internal attributes
            tag_dict.pop('_sa_instance_state', None)
            tag_id = tag_dict.get('id')
        else:
            # Nếu service trả về ID
            tag_id = created_tag

        logger.info(f"Successfully created tag '{request.name}' with ID: {tag_id}")

        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "id": tag_id,
                "message": "Tag created successfully",
                "name": request.name.strip()
            }
        )
    except IntegrityError as e:
        logger.error(f"Database integrity error: {str(e)}")

        if "duplicate" in str(e).lower() or "unique" in str(e).lower():
            return JSONResponse(
                status_code=status.HTTP_409_CONFLICT,
                content={"detail": "Tag with this name already exists", "error_code": "DUPLICATE_NAME"}
            )
        else:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "Database constraint violation", "error_code": "CONSTRAINT_VIOLATION"}
            )

    except SQLAlchemyError as e:
        logger.error(f"Database error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Database error occurred", "error_code": "DATABASE_ERROR"}
        )

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An unexpected error occurred", "error_code": "UNKNOWN_ERROR"}
        )

################## UPDATE TAG
@router.put('/{id}', status_code=status.HTTP_200_OK)
@inject
async def update(
    request: TagUpdateRequest,
    id: int,
    user=Depends(user),
    tag_service=Depends(Provide[Container.tag_service])
):
    """
    Update a tag by ID (Version 2 using HTTPException)
    """
    try:
        # Input validation
        if not request.name or not request.name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Tag name cannot be empty"
            )

        if id <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid tag ID"
            )

        # Update tag
        await tag_service.update(id, name=request.name.strip())

        logger.info(f"Successfully updated tag ID {id}")

        return {
            "id": id,
            "message": "Tag updated successfully",
            "name": request.name.strip()
        }

    except TagNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tag with ID {id} not found"
        )

    except ValueError as e:
        if "not found" in str(e).lower():
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tag with ID {id} not found"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )

    except IntegrityError as e:
        if "duplicate" in str(e).lower() or "unique" in str(e).lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Tag with this name already exists"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Database constraint violation"
            )

    except SQLAlchemyError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred"
        )

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred"
        )

@router.delete('/{id}', status_code=status.HTTP_200_OK)
@inject
async def delete(id: int, user=Depends(user), tag_service=Depends(Provide[Container.tag_service])):
    try:
        await tag_service.delete(id)
        return JSONResponse(status_code=status.HTTP_200_OK, content={"message": "Tag deleted successfully"})
    except IntegrityError as e:
        logger.error(f"Database integrity error: {str(e)}")

        if "duplicate" in str(e).lower() or "unique" in str(e).lower():
            return JSONResponse(
                status_code=status.HTTP_409_CONFLICT,
                content={"detail": "Tag with this name already exists", "error_code": "DUPLICATE_NAME"}
            )
        else:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": "Database constraint violation", "error_code": "CONSTRAINT_VIOLATION"}
            )

    except SQLAlchemyError as e:
        logger.error(f"Database error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Database error occurred", "error_code": "DATABASE_ERROR"}
        )

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An unexpected error occurred", "error_code": "UNKNOWN_ERROR"}
        )