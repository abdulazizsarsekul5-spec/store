from rest_framework import serializers

from genres.models import Genre
from movies.models import Country, Language, Movie, Studio, Tag, Trailer
from people.models import Person
from products.models import (
    Brand,
    Category,
    Order,
    Product,
    ProductImage,
    ProductReview,
    ProductTag,
)
from reviews.models import Review


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "parent",
            "is_active",
            "created_at",
            "updated_at",
        ]


class PersonSerializer(serializers.ModelSerializer):
    country_name = serializers.CharField(source="country.name", read_only=True)

    class Meta:
        model = Person
        fields = [
            "id",
            "name",
            "slug",
            "bio",
            "country",
            "country_name",
            "birth_date",
            "death_date",
            "image_url",
            "is_active",
            "created_at",
            "updated_at",
        ]


class GenreLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "name", "slug"]


class CountryLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ["id", "name", "slug", "code"]


class LanguageLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ["id", "name", "slug", "code"]


class TagLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name", "slug"]


class StudioLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = ["id", "name", "slug"]


class TrailerLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trailer
        fields = ["id", "title", "slug", "url", "is_official", "published_at"]


class MovieListSerializer(serializers.ModelSerializer):
    genres = GenreLiteSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = [
            "id",
            "title",
            "slug",
            "original_title",
            "year",
            "release_date",
            "duration_minutes",
            "rating",
            "is_published",
            "genres",
        ]


class MovieDetailSerializer(MovieListSerializer):
    countries = CountryLiteSerializer(many=True, read_only=True)
    languages = LanguageLiteSerializer(many=True, read_only=True)
    tags = TagLiteSerializer(many=True, read_only=True)
    studios = StudioLiteSerializer(many=True, read_only=True)
    trailers = TrailerLiteSerializer(many=True, read_only=True)

    class Meta(MovieListSerializer.Meta):
        fields = MovieListSerializer.Meta.fields + [
            "description",
            "countries",
            "languages",
            "tags",
            "studios",
            "trailers",
            "created_at",
            "updated_at",
        ]


class MovieWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = [
            "id",
            "title",
            "slug",
            "original_title",
            "description",
            "release_date",
            "year",
            "duration_minutes",
            "rating",
            "is_published",
            "genres",
            "countries",
            "languages",
            "tags",
            "studios",
        ]


class ReviewSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(source="movie.title", read_only=True)
    user_username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Review
        fields = [
            "id",
            "movie",
            "movie_title",
            "user",
            "user_username",
            "slug",
            "title",
            "body",
            "rating",
            "is_spoiler",
            "is_published",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]
        extra_kwargs = {
            "user": {"required": False},
        }


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "image", "alt_text", "is_primary", "created_at"]


class ProductTagLiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductTag
        fields = ["id", "name", "slug"]


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "is_active",
            "created_at",
            "updated_at",
        ]


class CategorySerializer(serializers.ModelSerializer):
    parent_name = serializers.CharField(source="parent.name", read_only=True)

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "parent",
            "parent_name",
            "is_active",
            "created_at",
            "updated_at",
        ]


class ProductListSerializer(serializers.ModelSerializer):
    brand_name = serializers.CharField(source="brand.name", read_only=True)
    categories = CategorySerializer(many=True, read_only=True)
    average_rating = serializers.DecimalField(
        max_digits=3, decimal_places=1, read_only=True
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "sku",
            "brand",
            "brand_name",
            "categories",
            "color",
            "price",
            "old_price",
            "stock",
            "is_available",
            "is_featured",
            "is_new_arrival",
            "is_top_selling",
            "average_rating",
            "created_at",
            "updated_at",
        ]


class ProductDetailSerializer(ProductListSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    tags = ProductTagLiteSerializer(many=True, read_only=True)

    class Meta(ProductListSerializer.Meta):
        fields = ProductListSerializer.Meta.fields + [
            "short_description",
            "description",
            "legacy_image",
            "images",
            "tags",
        ]


class ProductWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "sku",
            "brand",
            "categories",
            "tags",
            "short_description",
            "description",
            "legacy_image",
            "color",
            "price",
            "old_price",
            "stock",
            "is_available",
            "is_featured",
            "is_new_arrival",
            "is_top_selling",
        ]


class ProductReviewSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    user_username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = ProductReview
        fields = [
            "id",
            "product",
            "product_name",
            "user",
            "user_username",
            "rating",
            "title",
            "text",
            "is_published",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]
        extra_kwargs = {
            "user": {"required": False},
        }


class OrderSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "slug",
            "user",
            "user_username",
            "status",
            "total_amount",
            "comment",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["slug", "created_at", "updated_at"]
        extra_kwargs = {
            "user": {"required": False},
        }
