from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required  # Импорт для защиты страниц от гостей
from django.http import HttpResponseForbidden               # Импорт для выдачи ошибки, если юзер не автор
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

# 3. ИСПРАВЛЕННАЯ функция создания нового поста (теперь автоматически привязывает автора)
@login_required(login_url='login')
def post_create_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)  # Замораживаем сохранение
            post.author = request.user      # Принудительно пишем текущего юзера в поле author
            post.save()                     # Теперь сохраняем в базу данных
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


# =================================================================
# КОД ДЛЯ ДОМАШНЕГО ЗАДАНИЯ (ФУНКЦИОНАЛ ПОЛЬЗОВАТЕЛЯ):
# =================================================================

# 5. Список постов, принадлежащих авторизованному пользователю ("Мои посты")
@login_required(login_url='login')
def my_posts_view(request):
    # Достаем только те посты, которые создал именно этот залогиненный юзер
    posts = Post.objects.filter(author=request.user)
    return render(request, 'posts/my_posts.html', {'posts': posts})

# 6. Редактирование постов с обязательной проверкой User'а
@login_required(login_url='login')
def post_update_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # ПРОВЕРКА USER'A: если текущий юзер НЕ автор поста — выкидываем ошибку 403
    if post.author != request.user:
        return HttpResponseForbidden("Вы не можете редактировать чужие публикации!")
        
    if request.method == 'POST':
        # Передаем request.FILES, чтобы картинка (image) успешно обновлялась
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('my_posts')  # Перенаправляем обратно в "Мои посты"
    else:
        form = PostForm(instance=post)
        
    return render(request, 'posts/post_update.html', {'form': form, 'post': post})

# 7. Удаление постов с обязательной проверкой User'а
@login_required(login_url='login')
def post_delete_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # ПРОВЕРКА USER'A: если удалить пытается НЕ автор — блокируем
    if post.author != request.user:
        return HttpResponseForbidden("Вы не можете удалить чужую публикацию!")
        
    if request.method == 'POST':
        post.delete()
        return redirect('my_posts')  # После удаления возвращаем на список "Мои посты"
        
    return render(request, 'posts/post_delete_confirm.html', {'post': post})