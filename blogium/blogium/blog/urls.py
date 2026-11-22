
from django.urls import path

from . import views

urlpatterns = [
    # Если вызван URL без относительного адреса (шаблон — пустые кавычки),
    # то вызывается view-функция index() из файла views.py
    path('', views.index),
    path('<slug:category>/', views.category_posts),
    path('posts/<int:id>/',  views.post_detail),
] 
