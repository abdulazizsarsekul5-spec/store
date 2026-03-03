from django.contrib import admin

from .models import Person


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "country", "birth_date", "is_active")
    search_fields = ("name", "slug", "bio")
    list_filter = ("is_active", "country", "birth_date")
    prepopulated_fields = {"slug": ("name",)}
