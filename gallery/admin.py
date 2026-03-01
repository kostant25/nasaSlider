from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from adminsortable2.admin import SortableAdminMixin

from .models import SliderItem


@admin.register(SliderItem)
class SliderItemAdmin(SortableAdminMixin, admin.ModelAdmin):
    list_display = ('order', 'title', 'image_preview')
    list_display_links = ('title',)
    search_fields = ('title',)
    ordering = ('order',)

    def image_preview(self, obj):
        """Отображение миниатюры изображения в списке записей."""
        if obj.image:
            try:
                thumbnailer = obj.image.easy_thumbnails_thumbnailer
                thumb = thumbnailer.get_thumbnail({
                    'size': (80, 80),
                    'crop': True,
                    'upscale': True,
                })
                return format_html(
                    '<img src="{}" alt="{}" style="max-width: 80px; max-height: 80px; border-radius: 4px;" />',
                    thumb.url,
                    obj.title,
                )
            except Exception:
                try:
                    return format_html(
                        '<img src="{}" alt="{}" style="max-width: 80px; max-height: 80px; border-radius: 4px;" />',
                        obj.image.url,
                        obj.title,
                    )
                except Exception:
                    return mark_safe('<span style="color: #999;">—</span>')
        return mark_safe('<span style="color: #999;">—</span>')

    image_preview.short_description = 'Превью'
