from typing import List, Type, TypeVar

T = TypeVar("T")  # Generic Type

class BaseResource:
    @staticmethod
    def format_response_list(data: List, response_model: Type[T]) -> List[T]:
        """Convert a list of ORM objects to response model."""
        return [response_model.from_orm(item) for item in data]

    @staticmethod
    def format_response(item, response_model: Type[T]) -> T:
        """Convert single ORM object to response model."""
        return response_model.from_orm(item)
