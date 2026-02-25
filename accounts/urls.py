from django.urls import path
from . import views

from .views_auth import auth_terminal

urlpatterns = [
    # Единственная страница авторизации (твоя): login + register в одном шаблоне
    path("terminal/", auth_terminal, name="auth_terminal"),

    # Совместимость: старые URL оставляем, но ведём на terminal, чтобы не было дублей страниц
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),

    path("logout/", views.logout_view, name="logout"),
]
