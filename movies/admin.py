from django.contrib import admin

from .models import (
    Country,
    Credit,
    Episode,
    Image,
    Language,
    Movie,
    Season,
    Studio,
    Tag,
    Trailer,
)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "code", "is_active")
    search_fields = ("name", "slug", "code")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "code", "is_active")
    search_fields = ("name", "slug", "code")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    search_fields = ("name", "slug")
    list_filter = ()
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Studio)
class StudioAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "country", "founded_year", "is_active")
    search_fields = ("name", "slug", "country__name")
    list_filter = ("is_active", "country")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "slug",
        "year",
        "release_date",
        "duration_minutes",
        "rating",
        "is_published",
    )
    search_fields = ("title", "slug", "original_title", "description")
    list_filter = ("is_published", "genres", "countries", "languages", "studios")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("genres", "countries", "languages", "tags", "studios")


@admin.register(Trailer)
class TrailerAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "slug", "movie", "is_official", "published_at")
    search_fields = ("title", "slug", "movie__title", "url")
    list_filter = ("is_official", "published_at")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "slug", "movie", "image_type", "is_primary")
    search_fields = ("title", "slug", "movie__title", "image_url")
    list_filter = ("image_type", "is_primary")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ("id", "movie", "number", "title", "slug", "release_date")
    search_fields = ("title", "slug", "movie__title")
    list_filter = ("release_date",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ("id", "season", "number", "title", "slug", "air_date")
    search_fields = ("title", "slug", "season__movie__title")
    list_filter = ("air_date",)
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Credit)
class CreditAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "movie",
        "person",
        "role",
        "character_name",
        "billing_order",
        "slug",
    )
    search_fields = ("slug", "movie__title", "person__name", "character_name")
    list_filter = ("role", "movie")
