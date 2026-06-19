from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect
from .models import Post, Category
from .forms import PostForm, CategoryForm

# 1. Список всех постов (с добавлением категорий в контекст)
class PostListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()  # Передаем категории в шаблон
        return context

# 2. Детальное отображение одного поста
class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/post_detail.html'
    context_object_name = 'post'

# 3. Создание нового поста (с авто-привязкой автора)
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_create.html'
    success_url = reverse_lazy('post_list')
    login_url = 'login'

    def form_valid(self, form):
        form.instance.author = self.request.user  # Привязываем текущего юзера
        return super().form_valid(form)

# 4. Создание новой категории
class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'posts/category_create.html'
    success_url = reverse_lazy('post_list')


# =================================================================
# КОД ДЛЯ ДОМАШНЕГО ЗАДАНИЯ (ФУНКЦИОНАЛ ПОЛЬЗОВАТЕЛЯ НА КЛАССАХ):
# =================================================================

# 5. Список постов авторизованного пользователя ("Мои посты")
class MyPostsView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'posts/my_posts.html'
    context_object_name = 'posts'
    login_url = 'login'

    def get_queryset(self):
        # Фильтруем посты: только те, где автор — текущий пользователь
        return Post.objects.filter(author=self.request.user)

# 6. Редактирование поста (с проверкой на то, что юзер является автором)
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post_update.html'
    success_url = reverse_lazy('my_posts')
    login_url = 'login'

    # Тест-проверка: метод возвращает True, если юзер автор, иначе выдает ошибку 403 (Forbidden)
    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user

# 7. Удаление поста (с проверкой на то, что юзер является автором)
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'posts/post_delete_confirm.html'
    success_url = reverse_lazy('my_posts')
    login_url = 'login'

    # Такая же проверка на авторство перед удалением
    def test_func(self):
        post = self.get_object()
        return post.author == self.request.user