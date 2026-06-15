from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

# 1. Функция регистрации нового пользователя
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()       # Сохраняем пользователя в базу данных
            login(request, user)     # Автоматически логиним его после регистрации
            return redirect('post_list') # Перенаправляем на главную страницу с постами
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

# 2. Функция входа в аккаунт
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()   # Получаем пользователя из формы
            login(request, user)     # Авторизуем его в системе
            return redirect('post_list')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

# 3. Функция выхода из аккаунта
def logout_view(request):
    if request.method == 'POST' or request.method == 'GET':
        logout(request)              # Разлогиниваем пользователя
        return redirect('post_list')