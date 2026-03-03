from django.contrib import admin

from .models import Genre


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "parent", "is_active", "updated_at")
    search_fields = ("name", "slug", "description")
    list_filter = ("is_active", "parent")
    prepopulated_fields = {"slug": ("name",)}
