from django.shortcuts import render

from .models import SliderItem


def index(request):
    """Главная страница со слайдером фотографий."""
    slider_items = SliderItem.objects.all()
    return render(request, 'gallery/index.html', {'slider_items': slider_items})
