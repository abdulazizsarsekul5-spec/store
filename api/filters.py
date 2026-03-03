import django_filters

from genres.models import Genre
from movies.models import Movie
from people.models import Person
from products.models import Brand, Category, Order, Product, ProductReview
from reviews.models import Review


class MovieFilter(django_filters.FilterSet):
    genre = django_filters.CharFilter(field_name="genres__slug", lookup_expr="iexact")
    genre_id = django_filters.NumberFilter(field_name="genres__id")
    country = django_filters.CharFilter(
        field_name="countries__slug", lookup_expr="iexact"
    )
    language = django_filters.CharFilter(
        field_name="languages__slug", lookup_expr="iexact"
    )
    studio = django_filters.CharFilter(field_name="studios__slug", lookup_expr="iexact")
    tag = django_filters.CharFilter(field_name="tags__slug", lookup_expr="iexact")
    year_min = django_filters.NumberFilter(field_name="year", lookup_expr="gte")
    year_max = django_filters.NumberFilter(field_name="year", lookup_expr="lte")
    rating_min = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    rating_max = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")
    release_date_after = django_filters.DateFilter(
        field_name="release_date",
        lookup_expr="gte",
    )
    release_date_before = django_filters.DateFilter(
        field_name="release_date",
        lookup_expr="lte",
    )

    class Meta:
        model = Movie
        fields = [
            "is_published",
            "year",
            "genre",
            "genre_id",
            "country",
            "language",
            "studio",
            "tag",
            "year_min",
            "year_max",
            "rating_min",
            "rating_max",
            "release_date_after",
            "release_date_before",
        ]


class GenreFilter(django_filters.FilterSet):
    parent_id = django_filters.NumberFilter(field_name="parent__id")

    class Meta:
        model = Genre
        fields = ["is_active", "parent_id"]


class PersonFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(
        field_name="country__slug", lookup_expr="iexact"
    )
    born_after = django_filters.DateFilter(field_name="birth_date", lookup_expr="gte")
    born_before = django_filters.DateFilter(field_name="birth_date", lookup_expr="lte")

    class Meta:
        model = Person
        fields = ["is_active", "country", "born_after", "born_before"]


class ReviewFilter(django_filters.FilterSet):
    movie = django_filters.CharFilter(field_name="movie__slug", lookup_expr="iexact")
    movie_id = django_filters.NumberFilter(field_name="movie__id")
    user = django_filters.CharFilter(field_name="user__username", lookup_expr="iexact")
    rating_min = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    rating_max = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")

    class Meta:
        model = Review
        fields = [
            "movie",
            "movie_id",
            "user",
            "is_spoiler",
            "is_published",
            "rating",
            "rating_min",
            "rating_max",
        ]


class ProductFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(
        field_name="categories__slug", lookup_expr="iexact"
    )
    brand = django_filters.CharFilter(field_name="brand__slug", lookup_expr="iexact")
    min_price = django_filters.NumberFilter(field_name="price", lookup_expr="gte")
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr="lte")
    min_stock = django_filters.NumberFilter(field_name="stock", lookup_expr="gte")
    max_stock = django_filters.NumberFilter(field_name="stock", lookup_expr="lte")
    is_available = django_filters.BooleanFilter(field_name="is_available")
    is_featured = django_filters.BooleanFilter(field_name="is_featured")
    color = django_filters.CharFilter(field_name="color", lookup_expr="iexact")

    class Meta:
        model = Product
        fields = [
            "category",
            "brand",
            "min_price",
            "max_price",
            "min_stock",
            "max_stock",
            "is_available",
            "is_featured",
            "is_new_arrival",
            "is_top_selling",
            "color",
        ]


class ProductReviewFilter(django_filters.FilterSet):
    product = django_filters.CharFilter(
        field_name="product__slug", lookup_expr="iexact"
    )
    product_id = django_filters.NumberFilter(field_name="product__id")
    user = django_filters.CharFilter(field_name="user__username", lookup_expr="iexact")
    rating_min = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")
    rating_max = django_filters.NumberFilter(field_name="rating", lookup_expr="lte")

    class Meta:
        model = ProductReview
        fields = [
            "product",
            "product_id",
            "user",
            "rating_min",
            "rating_max",
            "is_published",
        ]


class BrandFilter(django_filters.FilterSet):
    class Meta:
        model = Brand
        fields = ["is_active"]


class CategoryFilter(django_filters.FilterSet):
    parent_id = django_filters.NumberFilter(field_name="parent__id")

    class Meta:
        model = Category
        fields = ["is_active", "parent_id"]


class OrderFilter(django_filters.FilterSet):
    user = django_filters.CharFilter(field_name="user__username", lookup_expr="iexact")
    status = django_filters.CharFilter(field_name="status", lookup_expr="iexact")
    created_after = django_filters.DateFilter(
        field_name="created_at", lookup_expr="date__gte"
    )
    created_before = django_filters.DateFilter(
        field_name="created_at", lookup_expr="date__lte"
    )

    class Meta:
        model = Order
        fields = ["user", "status", "created_after", "created_before"]
