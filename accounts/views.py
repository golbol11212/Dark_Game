from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render

from .forms import RegisterForm


def register_view(request):
    """
    Legacy endpoint.
    Раньше рендерил отдельную страницу register.html.
    Теперь оставляем только твою общую страницу auth.html (auth_terminal).
    """
    return redirect("auth_terminal")


def login_view(request):
    """
    Legacy endpoint.
    Раньше рендерил отдельную страницу login.html.
    Теперь оставляем только твою общую страницу auth.html (auth_terminal).
    """
    return redirect("auth_terminal")


def logout_view(request):
    logout(request)
    return redirect("home")
