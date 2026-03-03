from django.contrib.auth import get_user_model
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from genres.models import Genre
from movies.models import Country, Language, Movie, Studio, Tag, Trailer
from people.models import Person
from products.models import Brand, Category, Order, Product, ProductReview
from reviews.models import Review

from .filters import (
    BrandFilter,
    CategoryFilter,
    GenreFilter,
    MovieFilter,
    OrderFilter,
    PersonFilter,
    ProductFilter,
    ProductReviewFilter,
    ReviewFilter,
)
from .permissions import IsAuthorOrStaffOrReadOnly, IsStaffOrReadOnly
from .serializers import (
    BrandSerializer,
    CategorySerializer,
    CountryLiteSerializer,
    GenreSerializer,
    LanguageLiteSerializer,
    MovieDetailSerializer,
    MovieListSerializer,
    MovieWriteSerializer,
    OrderSerializer,
    PersonSerializer,
    ProductDetailSerializer,
    ProductListSerializer,
    ProductReviewSerializer,
    ProductWriteSerializer,
    ReviewSerializer,
)


def index(request):
    return render(request, "api/index.html")


def status(request):
    return JsonResponse({"status": "ok", "service": "api"})


class DefaultPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = "page_size"
    max_page_size = 100


class SchemaAwareMixin:
    required_tables = tuple()

    def schema_ready(self) -> bool:
        existing_tables = set(connection.introspection.table_names())
        return all(table_name in existing_tables for table_name in self.required_tables)

    def get_queryset(self):
        if not self.schema_ready():
            return self.queryset.model.objects.none()
        return super().get_queryset()

    def schema_error_response(self):
        return Response(
            {
                "status": status.HTTP_503_SERVICE_UNAVAILABLE,
                "message": "Database tables are not migrated for this endpoint.",
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    def create(self, request, *args, **kwargs):
        if not self.schema_ready():
            return self.schema_error_response()
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        if not self.schema_ready():
            return self.schema_error_response()
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        if not self.schema_ready():
            return self.schema_error_response()
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if not self.schema_ready():
            return self.schema_error_response()
        return super().destroy(request, *args, **kwargs)


class MovieViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (
        Movie._meta.db_table,
        Genre._meta.db_table,
        Country._meta.db_table,
        Language._meta.db_table,
        Tag._meta.db_table,
        Studio._meta.db_table,
        Trailer._meta.db_table,
        Movie.genres.through._meta.db_table,
        Movie.countries.through._meta.db_table,
        Movie.languages.through._meta.db_table,
        Movie.tags.through._meta.db_table,
        Movie.studios.through._meta.db_table,
        Movie.people.through._meta.db_table,
        Person._meta.db_table,
    )
    queryset = (
        Movie.objects.prefetch_related(
            "genres",
            "countries",
            "languages",
            "tags",
            "studios",
            "trailers",
        )
        .all()
        .distinct()
    )
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = MovieFilter
    search_fields = ["title", "original_title", "genres__name", "people__name"]
    ordering_fields = ["title", "year", "rating", "release_date", "created_at"]
    ordering = ["-release_date", "title"]
    lookup_field = "slug"
    pagination_class = DefaultPagination

    def get_serializer_class(self):
        if self.action == "list":
            return MovieListSerializer
        if self.action in {"create", "update", "partial_update"}:
            return MovieWriteSerializer
        return MovieDetailSerializer


class GenreViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (Genre._meta.db_table,)
    queryset = Genre.objects.select_related("parent").all()
    serializer_class = GenreSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = GenreFilter
    search_fields = ["name", "slug", "description"]
    ordering_fields = ["name", "created_at", "updated_at"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class PersonViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (Person._meta.db_table, Country._meta.db_table)
    queryset = Person.objects.select_related("country").all()
    serializer_class = PersonSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = PersonFilter
    search_fields = ["name", "slug", "bio", "country__name"]
    ordering_fields = ["name", "birth_date", "created_at", "updated_at"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class ReviewViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (
        Review._meta.db_table,
        Movie._meta.db_table,
        get_user_model()._meta.db_table,
    )
    queryset = Review.objects.select_related("movie", "user").all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthorOrStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = ReviewFilter
    search_fields = ["title", "body", "movie__title", "user__username"]
    ordering_fields = ["rating", "created_at", "updated_at"]
    ordering = ["-created_at"]
    lookup_field = "slug"
    pagination_class = DefaultPagination

    def perform_create(self, serializer):
        if (
            self.request.user
            and self.request.user.is_authenticated
            and not self.request.user.is_staff
        ):
            serializer.save(user=self.request.user)
        else:
            serializer.save()


class CountryViewSet(SchemaAwareMixin, viewsets.ReadOnlyModelViewSet):
    required_tables = (Country._meta.db_table,)
    queryset = Country.objects.all()
    serializer_class = CountryLiteSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "slug", "code"]
    ordering_fields = ["name", "code"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class LanguageViewSet(SchemaAwareMixin, viewsets.ReadOnlyModelViewSet):
    required_tables = (Language._meta.db_table,)
    queryset = Language.objects.all()
    serializer_class = LanguageLiteSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "slug", "code"]
    ordering_fields = ["name", "code"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class ProductViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (
        Product._meta.db_table,
        Brand._meta.db_table,
        Category._meta.db_table,
        ProductReview._meta.db_table,
        Product.categories.through._meta.db_table,
        Product.tags.through._meta.db_table,
    )
    queryset = (
        Product.objects.select_related("brand")
        .prefetch_related("categories", "tags", "images")
        .distinct()
    )
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = ProductFilter
    search_fields = ["name", "sku", "brand__name", "categories__name"]
    ordering_fields = ["name", "price", "stock", "created_at", "updated_at"]
    ordering = ["-created_at", "name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination

    def get_serializer_class(self):
        if self.action == "list":
            return ProductListSerializer
        if self.action in {"create", "update", "partial_update"}:
            return ProductWriteSerializer
        return ProductDetailSerializer


class BrandViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (Brand._meta.db_table,)
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = BrandFilter
    search_fields = ["name", "slug", "description"]
    ordering_fields = ["name", "created_at", "updated_at"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class CategoryViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (Category._meta.db_table,)
    queryset = Category.objects.select_related("parent").all()
    serializer_class = CategorySerializer
    permission_classes = [IsStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = CategoryFilter
    search_fields = ["name", "slug", "parent__name"]
    ordering_fields = ["name", "created_at", "updated_at"]
    ordering = ["name"]
    lookup_field = "slug"
    pagination_class = DefaultPagination


class ProductReviewViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (
        ProductReview._meta.db_table,
        Product._meta.db_table,
        get_user_model()._meta.db_table,
    )
    queryset = ProductReview.objects.select_related("product", "user").all()
    serializer_class = ProductReviewSerializer
    permission_classes = [IsAuthorOrStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = ProductReviewFilter
    search_fields = ["title", "text", "product__name", "user__username"]
    ordering_fields = ["rating", "created_at", "updated_at"]
    ordering = ["-created_at"]
    pagination_class = DefaultPagination

    def perform_create(self, serializer):
        if (
            self.request.user
            and self.request.user.is_authenticated
            and not self.request.user.is_staff
        ):
            serializer.save(user=self.request.user)
        else:
            serializer.save()


class OrderViewSet(SchemaAwareMixin, viewsets.ModelViewSet):
    required_tables = (
        Order._meta.db_table,
        get_user_model()._meta.db_table,
    )
    queryset = Order.objects.select_related("user").all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthorOrStaffOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_class = OrderFilter
    search_fields = ["slug", "user__username", "comment"]
    ordering_fields = ["created_at", "updated_at", "total_amount"]
    ordering = ["-created_at"]
    lookup_field = "slug"
    pagination_class = DefaultPagination

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user and user.is_authenticated and not user.is_staff:
            return queryset.filter(user=user)
        return queryset

    def perform_create(self, serializer):
        user = self.request.user
        if user and user.is_authenticated and not user.is_staff:
            serializer.save(user=user)
        else:
            serializer.save()
