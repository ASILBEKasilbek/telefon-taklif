from typing import Any, Generic, Optional, TypeVar

from django.db import models
from django.db.models import QuerySet

ModelType = TypeVar("ModelType", bound=models.Model)


class BaseRepository(Generic[ModelType]):
    """Generic repository for Django ORM operations."""

    model: type[ModelType]

    def get_queryset(self) -> QuerySet[ModelType]:
        return self.model.objects.all()

    def get_by_id(self, pk: int) -> Optional[ModelType]:
        try:
            return self.get_queryset().get(pk=pk)
        except self.model.DoesNotExist:
            return None

    def create(self, **kwargs: Any) -> ModelType:
        return self.model.objects.create(**kwargs)

    def update(self, instance: ModelType, **kwargs: Any) -> ModelType:
        for field, value in kwargs.items():
            setattr(instance, field, value)
        instance.save()
        return instance

    def delete(self, instance: ModelType) -> None:
        instance.delete()

    def list_all(self) -> QuerySet[ModelType]:
        return self.get_queryset()
