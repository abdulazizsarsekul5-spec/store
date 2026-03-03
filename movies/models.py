from django.db import models


class Country(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    code = models.CharField(max_length=10, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "countries"

    def __str__(self):
        return self.name


class Language(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    code = models.CharField(max_length=12, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Studio(models.Model):
    name = models.CharField(max_length=180, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    country = models.ForeignKey(
        Country,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="studios",
    )
    founded_year = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)
    original_title = models.CharField(max_length=220, blank=True)
    description = models.TextField(blank=True)
    release_date = models.DateField(null=True, blank=True)
    year = models.PositiveIntegerField(null=True, blank=True)
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0)
    is_published = models.BooleanField(default=True)
    genres = models.ManyToManyField("genres.Genre", related_name="movies", blank=True)
    countries = models.ManyToManyField(Country, related_name="movies", blank=True)
    languages = models.ManyToManyField(Language, related_name="movies", blank=True)
    tags = models.ManyToManyField(Tag, related_name="movies", blank=True)
    studios = models.ManyToManyField(Studio, related_name="movies", blank=True)
    people = models.ManyToManyField(
        "people.Person",
        through="Credit",
        related_name="movies",
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-release_date", "title"]

    def __str__(self):
        return self.title


class Trailer(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="trailers")
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    url = models.URLField()
    is_official = models.BooleanField(default=True)
    published_at = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["movie", "title"]

    def __str__(self):
        return f"{self.movie.title} - {self.title}"


class Image(models.Model):
    POSTER = "poster"
    BACKDROP = "backdrop"
    GALLERY = "gallery"
    IMAGE_TYPE_CHOICES = [
        (POSTER, "Poster"),
        (BACKDROP, "Backdrop"),
        (GALLERY, "Gallery"),
    ]

    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="images")
    title = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(max_length=220, unique=True)
    image_url = models.URLField()
    image_type = models.CharField(
        max_length=20,
        choices=IMAGE_TYPE_CHOICES,
        default=POSTER,
    )
    is_primary = models.BooleanField(default=False)

    class Meta:
        ordering = ["movie", "image_type", "id"]

    def __str__(self):
        if self.title:
            return self.title
        return f"{self.movie.title} {self.image_type}"


class Season(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="seasons")
    title = models.CharField(max_length=220, blank=True)
    slug = models.SlugField(max_length=240, unique=True)
    number = models.PositiveIntegerField()
    overview = models.TextField(blank=True)
    release_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["movie", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["movie", "number"],
                name="unique_season_per_movie",
            )
        ]

    def __str__(self):
        return f"{self.movie.title} - Season {self.number}"


class Episode(models.Model):
    season = models.ForeignKey(Season, on_delete=models.CASCADE, related_name="episodes")
    title = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True)
    number = models.PositiveIntegerField()
    overview = models.TextField(blank=True)
    air_date = models.DateField(null=True, blank=True)
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)

    class Meta:
        ordering = ["season", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["season", "number"],
                name="unique_episode_per_season",
            )
        ]

    def __str__(self):
        return f"{self.season} - E{self.number}: {self.title}"


class Credit(models.Model):
    CAST = "cast"
    DIRECTOR = "director"
    WRITER = "writer"
    PRODUCER = "producer"
    CREW = "crew"
    ROLE_CHOICES = [
        (CAST, "Cast"),
        (DIRECTOR, "Director"),
        (WRITER, "Writer"),
        (PRODUCER, "Producer"),
        (CREW, "Crew"),
    ]

    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="credits")
    person = models.ForeignKey("people.Person", on_delete=models.CASCADE, related_name="credits")
    slug = models.SlugField(max_length=260, unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=CAST)
    character_name = models.CharField(max_length=180, blank=True)
    billing_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["movie", "billing_order", "person__name"]
        constraints = [
            models.UniqueConstraint(
                fields=["movie", "person", "role", "character_name"],
                name="unique_credit_per_movie_person_role_character",
            )
        ]

    def __str__(self):
        if self.character_name:
            return f"{self.person.name} as {self.character_name} ({self.movie.title})"
        return f"{self.person.name} - {self.role} ({self.movie.title})"
