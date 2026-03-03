from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class WatchlistItem(models.Model):
    PLANNED = "planned"
    WATCHING = "watching"
    COMPLETED = "completed"
    DROPPED = "dropped"
    STATUS_CHOICES = [
        (PLANNED, _("Planned")),
        (WATCHING, _("Watching")),
        (COMPLETED, _("Completed")),
        (DROPPED, _("Dropped")),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="watchlist_items",
    )
    movie = models.ForeignKey(
        "movies.Movie",
        on_delete=models.CASCADE,
        related_name="watchlist_items",
    )
    slug = models.SlugField(max_length=240, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PLANNED)
    priority = models.PositiveSmallIntegerField(default=1)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "movie"],
                name="unique_watchlist_item_per_user_movie",
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.movie.title} ({self.status})"
