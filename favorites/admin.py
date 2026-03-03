from django.contrib import admin

from .models import Favorite


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "slug", "created_at")
    search_fields = ("slug", "user__username", "movie__title")
    list_filter = ("created_at",)
