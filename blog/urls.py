from django.contrib import admin
from django.urls import path
from posts.views import post_list_view, post_detail_view, post_create_view, category_create_view  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('posts/', post_list_view, name='post_list'),             
    path('posts/<int:pk>/', post_detail_view, name='post_detail'), 
    path('posts/create/', post_create_view, name='post_create'),
    path('categories/create/', category_create_view, name='category_create'),
]