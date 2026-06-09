from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category
from .forms import PostForm, CategoryForm

# 1. Функция отображения списка всех постов
def post_list_view(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    return render(request, 'posts/post_list.html', {'posts': posts, 'categories': categories})

# 2. Функция отображения одного конкретного поста
def post_detail_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})

# 3. Функция создания нового поста через форму
def post_create_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'posts/post_create.html', {'form': form})

# 4. Функция создания новой категории через форму
def category_create_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = CategoryForm()
    return render(request, 'posts/category_create.html', {'form': form})