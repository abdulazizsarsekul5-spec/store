from django.conf import settings
from django.db import models


class Review(models.Model):
    movie = models.ForeignKey("movies.Movie", on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    slug = models.SlugField(max_length=240, unique=True)
    title = models.CharField(max_length=200, blank=True)
    body = models.TextField()
    rating = models.PositiveSmallIntegerField(default=1)
    is_spoiler = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["movie", "user"],
                name="unique_review_per_user_movie",
            )
        ]

    def __str__(self):
        return f"Review by {self.user} for {self.movie.title}"
