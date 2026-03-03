from django.contrib import admin

from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "movie",
        "user",
        "slug",
        "rating",
        "is_spoiler",
        "is_published",
        "created_at",
    )
    search_fields = ("slug", "title", "body", "movie__title", "user__username")
    list_filter = ("is_spoiler", "is_published", "rating", "created_at")
    prepopulated_fields = {"slug": ("title",)}
