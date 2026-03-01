from django.db import models
from filer.fields.image import FilerImageField


class SliderItem(models.Model):
    """Элемент слайдера с изображением."""

    title = models.CharField(
        'Название',
        max_length=255,
    )
    image = FilerImageField(
        verbose_name='Изображение',
        on_delete=models.CASCADE,
        related_name='slider_items',
        null=True,
        blank=True,
    )
    order = models.PositiveIntegerField(
        'Порядок',
        default=0,
    )

    class Meta:
        ordering = ['order']
        verbose_name = 'Элемент слайдера'
        verbose_name_plural = 'Элементы слайдера'

    def __str__(self):
        return self.title
