from django.contrib import admin

from .models import WatchlistItem


@admin.register(WatchlistItem)
class WatchlistItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "movie",
        "slug",
        "status",
        "priority",
        "updated_at",
    )
    search_fields = ("slug", "notes", "user__username", "movie__title")
    list_filter = ("status", "priority", "updated_at")
