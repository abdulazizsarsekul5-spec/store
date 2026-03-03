from uuid import uuid4

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from movies.models import Movie

from .models import WatchlistItem


def _watchlist_slug(username, movie_slug):
    raw = f"watchlist-{username}-{movie_slug}-{uuid4().hex[:8]}"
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
    selected_status = request.GET.get("status", "").strip()
    valid_statuses = {choice[0] for choice in WatchlistItem.STATUS_CHOICES}

    queryset = WatchlistItem.objects.filter(user=request.user).select_related("movie")
    if selected_status in valid_statuses:
        queryset = queryset.filter(status=selected_status)
    else:
        selected_status = ""

    context = {
        "watchlist_items": queryset.order_by("-updated_at"),
        "selected_status": selected_status,
        "status_choices": WatchlistItem.STATUS_CHOICES,
    }
    return render(request, "watchlist/watchlist_list.html", context)


@login_required
@require_POST
def toggle_watchlist(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    item = WatchlistItem.objects.filter(user=request.user, movie=movie).first()

    if item:
        item.delete()
        messages.info(request, "Movie removed from watchlist.")
    else:
        requested_status = request.POST.get("status", WatchlistItem.PLANNED).strip()
        valid_statuses = {choice[0] for choice in WatchlistItem.STATUS_CHOICES}
        status = requested_status if requested_status in valid_statuses else WatchlistItem.PLANNED
        WatchlistItem.objects.create(
            user=request.user,
            movie=movie,
            slug=_watchlist_slug(request.user.username, movie.slug),
            status=status,
        )
        messages.success(request, "Movie added to watchlist.")

    return _redirect_back(request, movie.slug)


@login_required
@require_POST
def set_status(request, slug):
    movie = get_object_or_404(Movie, slug=slug)
    requested_status = request.POST.get("status", "").strip()
    valid_statuses = {choice[0] for choice in WatchlistItem.STATUS_CHOICES}

    if requested_status not in valid_statuses:
        messages.error(request, "Invalid watchlist status.")
        return _redirect_back(request, movie.slug)

    item, created = WatchlistItem.objects.get_or_create(
        user=request.user,
        movie=movie,
        defaults={
            "slug": _watchlist_slug(request.user.username, movie.slug),
            "status": requested_status,
        },
    )

    if created:
        messages.success(request, "Movie added to watchlist.")
    else:
        item.status = requested_status
        item.save(update_fields=["status", "updated_at"])
        messages.success(request, "Watchlist status updated.")

    return _redirect_back(request, movie.slug)
