from django.contrib import admin
from django.urls import path, include # <-- Добавили include для путей пользователей
from posts.views import (
    post_list_view, 
    post_detail_view, 
    post_create_view, 
    category_create_view,
    my_posts_view,      # <-- Добавили импорт списка "Мои посты"
    post_update_view,    # <-- Добавили импорт редактирования
    post_delete_view     # <-- Добавили импорт удаления
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('posts/', post_list_view, name='post_list'),             
    path('posts/<int:pk>/', post_detail_view, name='post_detail'), 
    path('posts/create/', post_create_view, name='post_create'),
    path('categories/create/', category_create_view, name='category_create'),
    
    # =================================================================
    # НОВЫЕ МАРШРУТЫ ДЛЯ ТВОЕГО ДЗ (СТРОГО ВНУТРИ ПРОЕКТА HOMEWORK1):
    # =================================================================
    path('posts/my/', my_posts_view, name='my_posts'),                              # Страница "Мои посты"
    path('posts/<int:pk>/update/', post_update_view, name='post_update'),            # Страница редактирования
    path('posts/<int:pk>/delete/', post_delete_view, name='post_delete'),            # Страница удаления
    
    # Подключение путей авторизации (вход, выход, регистрация)
    path('', include('users.urls')),
]