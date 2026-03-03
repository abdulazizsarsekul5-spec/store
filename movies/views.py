from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import DatabaseError
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from favorites.models import Favorite
from genres.models import Genre
from watchlist.models import WatchlistItem

from .models import Movie


class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        user = self.request.user
        return user.is_staff or user.is_superuser


class MovieListView(ListView):
    model = Movie
    template_name = "movies/movie_list.html"
    context_object_name = "movies"
    paginate_by = 12

    sort_map = {
        "newest": ("-release_date", "-id"),
        "oldest": ("release_date", "id"),
        "title_asc": ("title", "id"),
        "title_desc": ("-title", "id"),
        "rating_desc": ("-rating", "-id"),
        "rating_asc": ("rating", "id"),
    }

    sort_options = [
        ("newest", _("Newest")),
        ("oldest", _("Oldest")),
        ("title_asc", _("Title A-Z")),
        ("title_desc", _("Title Z-A")),
        ("rating_desc", _("Highest rating")),
        ("rating_asc", _("Lowest rating")),
    ]

    def get_queryset(self):
        self.db_error = False
        self.search_query = self.request.GET.get("q", "").strip()
        self.selected_genre = self.request.GET.get("genre", "").strip()
        requested_sort = self.request.GET.get("sort", "newest").strip()
        self.selected_sort = requested_sort if requested_sort in self.sort_map else "newest"

        try:
            queryset = Movie.objects.prefetch_related("genres").all()

            if self.search_query:
                queryset = queryset.filter(
                    Q(title__icontains=self.search_query)
                    | Q(original_title__icontains=self.search_query)
                    | Q(description__icontains=self.search_query)
                )

            if self.selected_genre:
                queryset = queryset.filter(genres__slug=self.selected_genre)

            queryset = queryset.distinct().order_by(*self.sort_map[self.selected_sort])
            # Force a tiny DB hit here so DB errors are caught before pagination.
            list(queryset[:1])
            return queryset
        except DatabaseError:
            self.db_error = True
            return []

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context["genres"] = Genre.objects.filter(is_active=True).order_by("name")
        except DatabaseError:
            context["genres"] = []
        context["search_query"] = self.search_query
        context["selected_genre"] = self.selected_genre
        context["selected_sort"] = self.selected_sort
        context["sort_options"] = self.sort_options
        if "paginator" in context and context["paginator"] is not None:
            context["results_count"] = context["paginator"].count
        else:
            context["results_count"] = 0
        context["db_error"] = getattr(self, "db_error", False)

        query_params = self.request.GET.copy()
        query_params.pop("page", None)
        context["query_string"] = query_params.urlencode()
        return context

    def get_paginate_by(self, queryset):
        if getattr(self, "db_error", False):
            return None
        return self.paginate_by

    def get(self, request, *args, **kwargs):
        try:
            response = super().get(request, *args, **kwargs)
            response.render()
            return response
        except DatabaseError:
            fallback_context = {
                "movies": [],
                "genres": [],
                "search_query": request.GET.get("q", "").strip(),
                "selected_genre": request.GET.get("genre", "").strip(),
                "selected_sort": request.GET.get("sort", "newest").strip(),
                "sort_options": self.sort_options,
                "results_count": 0,
                "query_string": "",
                "db_error": True,
            }
            return render(request, self.template_name, fallback_context, status=200)


class MovieDetailView(DetailView):
    model = Movie
    template_name = "movies/movie_detail.html"
    context_object_name = "movie"

    def get_queryset(self):
        return Movie.objects.prefetch_related(
            "genres",
            "countries",
            "languages",
            "tags",
            "studios",
            "trailers",
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["current_path"] = self.request.get_full_path()

        if self.request.user.is_authenticated:
            context["is_favorite"] = Favorite.objects.filter(
                user=self.request.user,
                movie=self.object,
            ).exists()
            context["watchlist_item"] = WatchlistItem.objects.filter(
                user=self.request.user,
                movie=self.object,
            ).first()
            context["watchlist_status_choices"] = WatchlistItem.STATUS_CHOICES
        else:
            context["is_favorite"] = False
            context["watchlist_item"] = None
            context["watchlist_status_choices"] = WatchlistItem.STATUS_CHOICES

        return context


class MovieCreateView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = Movie
    template_name = "movies/movie_form.html"
    fields = [
        "title",
        "slug",
        "original_title",
        "description",
        "release_date",
        "year",
        "duration_minutes",
        "rating",
        "is_published",
        "genres",
        "countries",
        "languages",
        "tags",
        "studios",
    ]

    def get_success_url(self):
        return reverse_lazy("movies:detail", kwargs={"slug": self.object.slug})


class MovieUpdateView(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    model = Movie
    template_name = "movies/movie_form.html"
    fields = [
        "title",
        "slug",
        "original_title",
        "description",
        "release_date",
        "year",
        "duration_minutes",
        "rating",
        "is_published",
        "genres",
        "countries",
        "languages",
        "tags",
        "studios",
    ]

    def get_success_url(self):
        return reverse_lazy("movies:detail", kwargs={"slug": self.object.slug})


class MovieDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = Movie
    template_name = "movies/movie_confirm_delete.html"
    success_url = reverse_lazy("movies:index")
