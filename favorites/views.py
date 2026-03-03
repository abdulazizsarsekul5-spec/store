from uuid import uuid4

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from movies.models import Movie

from .models import Favorite


def _favorite_slug(username, movie_slug):
    raw = f"favorite-{username}-{movie_slug}-{uuid4().hex[:8]}"
    return slugify(raw)[:240]


def _redirect_back(request, movie_slug):
    next_url = request.POST.get("next")
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(next_url)
    return redirect("movies:detail", slug=movie_slug)


@login_required
def index(request):
    favorites = (
        Favorite.objects.filter(user=request.user)
        .select_related("movie")
        .order_by("-created_at")
    )
    return render(request, "favorites/favorite_list.html", {"favorites": favorites})


@login_required
@require_POST
def toggle_favorite(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        movie=movie,
        defaults={"slug": _favorite_slug(request.user.username, movie.slug)},
    )

    if created:
        messages.success(request, "Movie added to favorites.")
    else:
        favorite.delete()
        messages.info(request, "Movie removed from favorites.")

    return _redirect_back(request, movie.slug)
