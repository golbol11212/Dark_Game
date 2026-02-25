from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render

GAMES = [
    {
        "slug": "snake",
        "title": "Змейка",
        "description": "Классическая змейка на canvas (заготовка).",
    },
    {
        "slug": "pong",
        "title": "Pong",
        "description": "Аркада с ракетками (заготовка).",
    },
    {
        "slug": "shadow-core-collector",
        "title": "Shadow Core — The Collector",
        "description": "Rogue-lite survival: коллекция скиллов + боссы + способности.",
    },
    {
        "slug": "cube-siege-hardcore",
        "title": "CUBE SIEGE — Hardcore TD",
        "description": "Tower Defense: строй башни, переживай волны, прокачивайся.",
    },
]


def home(request):
    return render(request, "accounts/mal.html", {"games": GAMES})


def game_list(request):
    """
    Legacy endpoint.
    Раньше рендерил отдельную страницу списка игр.
    Теперь оставляем одну страницу-лендинг со списком: templates/accounts/mal.html (home).
    """
    return redirect("home")


@login_required
def game_detail(request, slug: str):
    game = next((g for g in GAMES if g["slug"] == slug), None)
    if not game:
        raise Http404("Игра не найдена")

    # Для полноэкранных игр отдаём отдельный шаблон напрямую (без base.html/шапки)
    if slug in {"shadow-core-collector", "cube-siege-hardcore"}:
        return render(request, f"games/{slug}.html", {"game": game})

    return render(request, "games/game_detail.html", {"game": game})
