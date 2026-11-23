
from django.urls import path

from . import views

app_name = 'blog'

urlpatterns = [
     path('', views.index, name='index'),
    # Если вызван URL без относительного адреса (шаблон — пустые кавычки),
    # то вызывается view-функция index() из файла views.py
    #path('', include('blog.urls'), name='index'),
    #path('posts/<int:id>/',  views.post_detail, name='post_detail'),
    #path('category/<slug:category_slug>/', views.category_posts, name='category_posts'),
    ##path('pages/<str:name>/', views.pages, name='pages'),

]
