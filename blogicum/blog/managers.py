"""Менеджеры моделей приложения blog."""

from django.db import models
from django.utils import timezone


class PostManager(models.Manager):
    """Менеджер публикаций: правила видимости в одном месте."""

    def published(self):
        return self.get_queryset().select_related(
            'category', 'location', 'author',
        ).filter(
            is_published=True,
            category__is_published=True,
            pub_date__lte=timezone.now(),
        )
