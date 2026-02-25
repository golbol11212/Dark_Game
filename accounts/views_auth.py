from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .forms import RegisterForm


def auth_terminal(request):
    """
    Рендерит твою страницу templates/accounts/auth.html, но с реальной Django-логикой:
    - login: POST action=login
    - register: POST action=register
    """
    if request.user.is_authenticated:
        return redirect("home")

    login_error = None
    register_error = None

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "login":
            username = request.POST.get("username", "").strip()
            password = request.POST.get("password", "")
            user = authenticate(request, username=username, password=password)
            if user is None:
                login_error = "Неверный логин или пароль."
            else:
                login(request, user)
                return redirect("home")

        elif action == "register":
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Аккаунт создан. Теперь войдите.")
                return redirect("auth_terminal")
            register_error = "Проверь поля регистрации (логин может быть занят, пароль слишком простой и т.д.)."

        else:
            login_error = "Неизвестное действие."

    return render(
        request,
        "accounts/auth.html",
        {
            "login_error": login_error,
            "register_error": register_error,
        },
    )
