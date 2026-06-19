from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView  # 1. ДОБАВИЛИ ИМПОРТ ТУТ

# Импортируем все наши новые классы-представления
from posts.views import (
    PostListView, PostDetailView, PostCreateView, 
    CategoryCreateView, MyPostsView, PostUpdateView, PostDeleteView
)

urlpatterns = [
    # 2. ВСТАВИЛИ СЮДА: Перенаправляет пустой путь '/' на '/posts/'
    path('', RedirectView.as_view(url='posts/', permanent=False)), 
    
    path('admin/', admin.site.urls),
    
    # Маршруты блога
    path('posts/', PostListView.as_view(), name='post_list'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('posts/create/', PostCreateView.as_view(), name='post_create'), 
    path('categories/create/', CategoryCreateView.as_view(), name='category_create'),
    
    # Пользовательский функционал (ДЗ)
    path('posts/my/', MyPostsView.as_view(), name='my_posts'),
    path('posts/<int:pk>/update/', PostUpdateView.as_view(), name='post_update'),
    path('posts/<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
    
    # Подключение авторизации пользователей
    # (Джанго проверит пути из users.urls, если они не пустые, например login/)
    path('', include('users.urls')), 
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)