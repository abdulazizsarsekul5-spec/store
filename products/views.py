from __future__ import annotations

from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import Avg, Count, Prefetch, Q
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from core.currency import resolve_currency
from core.permissions import is_manager_user

from .forms import BrandForm, CategoryForm, ProductForm, ProductReviewForm
from .models import Brand, Category, Product, ProductReview, WishlistItem

PRODUCTS_PER_PAGE = 12

SORT_OPTIONS = {
    "new": {"label": _("Newest first"), "ordering": ("-created_at", "name")},
    "price_asc": {"label": _("Price: low to high"), "ordering": ("price", "name")},
    "price_desc": {"label": _("Price: high to low"), "ordering": ("-price", "name")},
    "name": {"label": _("Name A-Z"), "ordering": ("name",)},
    "rating": {"label": _("Rating"), "ordering": ("-avg_rating", "name")},
}


def _is_manager(user) -> bool:
    return is_manager_user(user)


def _base_products_qs():
    return (
        Product.objects.select_related("brand")
        .prefetch_related(
            "categories",
            "tags",
            "images",
            Prefetch(
                "reviews",
                queryset=ProductReview.objects.select_related("user").order_by(
                    "-created_at"
                ),
            ),
        )
        .annotate(avg_rating=Avg("reviews__rating"))
        .distinct()
    )


def _parse_decimal(raw_value: str) -> Decimal | None:
    if not raw_value:
        return None
    try:
        return Decimal(raw_value)
    except (InvalidOperation, TypeError):
        return None


def _query_string_without_page(request) -> str:
    params = request.GET.copy()
    params.pop("page", None)
    return params.urlencode()


def _apply_filters(
    queryset,
    *,
    q: str,
    category: str,
    brand: str,
    color: str,
    min_price: Decimal | None,
    max_price: Decimal | None,
):
    if q:
        queryset = queryset.filter(
            Q(name__icontains=q)
            | Q(sku__icontains=q)
            | Q(brand__name__icontains=q)
            | Q(categories__name__icontains=q)
        )
    if category:
        queryset = queryset.filter(categories__slug=category)
    if brand:
        queryset = queryset.filter(brand__slug=brand)
    if color:
        queryset = queryset.filter(color=color)
    if min_price is not None:
        queryset = queryset.filter(price__gte=min_price)
    if max_price is not None:
        queryset = queryset.filter(price__lte=max_price)
    return queryset.distinct()


def _build_sidebar_counts():
    category_counts = Category.objects.filter(is_active=True).annotate(
        total=Count("products", filter=Q(products__is_available=True), distinct=True)
    )
    brand_counts = Brand.objects.filter(is_active=True).annotate(
        total=Count("products", filter=Q(products__is_available=True), distinct=True)
    )

    color_counts = {choice[0]: 0 for choice in Product.COLOR_CHOICES}
    for item in (
        Product.objects.filter(is_available=True)
        .values("color")
        .annotate(total=Count("id"))
        .order_by()
    ):
        color_counts[item["color"]] = item["total"]

    return {
        "category_counts": category_counts,
        "brand_counts": brand_counts,
        "color_counts": color_counts,
    }


def _pricing_context(request):
    currency = resolve_currency(request)
    return {
        "currency": currency,
        "currency_symbol_label": currency,
    }


def shop(request):
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    brand = request.GET.get("brand", "").strip()
    color = request.GET.get("color", "").strip()
    sort = request.GET.get("sort", "new").strip()

    min_price = _parse_decimal(request.GET.get("min_price", ""))
    max_price = _parse_decimal(request.GET.get("max_price", ""))

    products_qs = _base_products_qs().filter(is_available=True)
    products_qs = _apply_filters(
        products_qs,
        q=q,
        category=category,
        brand=brand,
        color=color,
        min_price=min_price,
        max_price=max_price,
    )

    sort_config = SORT_OPTIONS.get(sort, SORT_OPTIONS["new"])
    products_qs = products_qs.order_by(*sort_config["ordering"])

    paginator = Paginator(products_qs, PRODUCTS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get("page"))
    wishlist_ids = set()
    if request.user.is_authenticated:
        wishlist_ids = set(
            WishlistItem.objects.filter(
                user=request.user, product__in=page_obj.object_list
            ).values_list("product_id", flat=True)
        )

    sidebar = _build_sidebar_counts()
    pricing = _pricing_context(request)

    context = {
        "products": page_obj.object_list,
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
        "total_products": paginator.count,
        "filters": {
            "q": q,
            "category": category,
            "brand": brand,
            "color": color,
            "sort": sort if sort in SORT_OPTIONS else "new",
            "min_price": request.GET.get("min_price", "").strip(),
            "max_price": request.GET.get("max_price", "").strip(),
        },
        "sort_options": [
            {"key": key, "label": data["label"]} for key, data in SORT_OPTIONS.items()
        ],
        "query_string": _query_string_without_page(request),
        "wishlist_product_ids": wishlist_ids,
        **sidebar,
        **pricing,
    }
    return render(request, "products/shop.html", context)


def single(request, slug=None):
    queryset = _base_products_qs().filter(is_available=True)

    if slug:
        product = get_object_or_404(queryset, slug=slug)
    else:
        raw_id = request.GET.get("id", "").strip()
        product = None
        if raw_id.isdigit():
            product = queryset.filter(pk=int(raw_id)).first()
        if product is None:
            product = queryset.first()
        if product is None:
            raise Http404(_("Product not found"))
        return redirect("products:single_detail", slug=product.slug)

    related_products = (
        queryset.filter(categories__in=product.categories.all())
        .exclude(pk=product.pk)
        .distinct()[:8]
    )
    featured_products = queryset.filter(is_featured=True).exclude(pk=product.pk)[:6]
    latest_reviews = product.reviews.select_related("user").filter(is_published=True)[
        :10
    ]
    is_in_wishlist = False
    wishlist_product_ids = set()
    if request.user.is_authenticated:
        is_in_wishlist = WishlistItem.objects.filter(
            user=request.user,
            product=product,
        ).exists()
        wishlist_product_ids = set(
            WishlistItem.objects.filter(user=request.user).values_list(
                "product_id", flat=True
            )
        )

    pricing = _pricing_context(request)

    context = {
        "product": product,
        "related_products": related_products,
        "featured_products": featured_products,
        "reviews": latest_reviews,
        "review_form": ProductReviewForm(),
        "can_manage_product": _is_manager(request.user),
        "is_in_wishlist": is_in_wishlist,
        "wishlist_product_ids": wishlist_product_ids,
        **pricing,
    }
    return render(request, "products/single.html", context)


@require_POST
@login_required
def review_create(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    review = ProductReview.objects.filter(product=product, user=request.user).first()
    form = ProductReviewForm(request.POST, instance=review)

    if form.is_valid():
        obj = form.save(commit=False)
        obj.product = product
        obj.user = request.user
        obj.save()
        messages.success(request, _("Your review has been saved."))
    else:
        messages.error(request, _("Please fix review form errors."))

    return redirect("products:single_detail", slug=slug)


@require_POST
@login_required
def wishlist_add(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    WishlistItem.objects.get_or_create(user=request.user, product=product)
    messages.success(request, _("Product added to wishlist."))
    return redirect(request.POST.get("next") or product.get_absolute_url())


@require_POST
@login_required
def wishlist_remove(request, slug):
    product = get_object_or_404(Product, slug=slug)
    WishlistItem.objects.filter(user=request.user, product=product).delete()
    messages.info(request, _("Product removed from wishlist."))
    return redirect(request.POST.get("next") or "products:wishlist")


@login_required
def wishlist(request):
    items = (
        WishlistItem.objects.select_related("product", "product__brand")
        .prefetch_related("product__categories", "product__images")
        .filter(user=request.user)
    )

    pricing = _pricing_context(request)
    wishlist_product_ids = set(items.values_list("product_id", flat=True))
    context = {
        "wishlist_items": items,
        "wishlist_product_ids": wishlist_product_ids,
        **pricing,
    }
    return render(request, "products/wishlist.html", context)


def autocomplete(request):
    q = request.GET.get("q", "").strip()
    payload = []
    if len(q) >= 2:
        results = (
            Product.objects.filter(is_available=True, name__icontains=q)
            .values("name", "slug")
            .order_by("name")[:8]
        )
        payload = [
            {
                "name": row["name"],
                "slug": row["slug"],
                "url": reverse("products:single_detail", kwargs={"slug": row["slug"]}),
            }
            for row in results
        ]
    return JsonResponse({"results": payload})


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = "users:login"

    def test_func(self):
        return _is_manager(self.request.user)


class ProductManageListView(StaffRequiredMixin, ListView):
    model = Product
    template_name = "products/manage_product_list.html"
    context_object_name = "products"
    paginate_by = 20

    def get_queryset(self):
        queryset = (
            Product.objects.select_related("brand")
            .prefetch_related("categories")
            .order_by("-created_at")
        )
        query = self.request.GET.get("q", "").strip()
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query)
                | Q(sku__icontains=query)
                | Q(brand__name__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        context["query_string"] = _query_string_without_page(self.request)
        context["currency"] = resolve_currency(self.request)
        return context


class ProductCreateView(StaffRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = "products/manage_product_form.html"
    success_url = reverse_lazy("products:manage_list")

    def form_valid(self, form):
        messages.success(self.request, _("Product created successfully."))
        return super().form_valid(form)


class ProductUpdateView(StaffRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = "products/manage_product_form.html"
    success_url = reverse_lazy("products:manage_list")

    def form_valid(self, form):
        messages.success(self.request, _("Product updated successfully."))
        return super().form_valid(form)


class ProductDeleteView(StaffRequiredMixin, DeleteView):
    model = Product
    template_name = "products/manage_product_confirm_delete.html"
    success_url = reverse_lazy("products:manage_list")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, _("Product deleted."))
        return super().delete(request, *args, **kwargs)


class BrandManageListView(StaffRequiredMixin, ListView):
    model = Brand
    template_name = "products/manage_brand_list.html"
    context_object_name = "brands"
    paginate_by = 20

    def get_queryset(self):
        queryset = Brand.objects.annotate(total_products=Count("products")).order_by(
            "name"
        )
        query = self.request.GET.get("q", "").strip()
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        context["query_string"] = _query_string_without_page(self.request)
        return context


class BrandCreateView(StaffRequiredMixin, CreateView):
    model = Brand
    form_class = BrandForm
    template_name = "products/manage_brand_form.html"
    success_url = reverse_lazy("products:manage_brands")

    def form_valid(self, form):
        messages.success(self.request, _("Brand created successfully."))
        return super().form_valid(form)


class BrandUpdateView(StaffRequiredMixin, UpdateView):
    model = Brand
    form_class = BrandForm
    template_name = "products/manage_brand_form.html"
    success_url = reverse_lazy("products:manage_brands")

    def form_valid(self, form):
        messages.success(self.request, _("Brand updated successfully."))
        return super().form_valid(form)


class BrandDeleteView(StaffRequiredMixin, DeleteView):
    model = Brand
    template_name = "products/manage_brand_confirm_delete.html"
    success_url = reverse_lazy("products:manage_brands")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, _("Brand deleted."))
        return super().delete(request, *args, **kwargs)


class CategoryManageListView(StaffRequiredMixin, ListView):
    model = Category
    template_name = "products/manage_category_list.html"
    context_object_name = "categories"
    paginate_by = 20

    def get_queryset(self):
        queryset = Category.objects.select_related("parent").annotate(
            total_products=Count("products")
        )
        query = self.request.GET.get("q", "").strip()
        if query:
            queryset = queryset.filter(name__icontains=query)
        return queryset.order_by("name")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        context["query_string"] = _query_string_without_page(self.request)
        return context


class CategoryCreateView(StaffRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "products/manage_category_form.html"
    success_url = reverse_lazy("products:manage_categories")

    def form_valid(self, form):
        messages.success(self.request, _("Category created successfully."))
        return super().form_valid(form)


class CategoryUpdateView(StaffRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = "products/manage_category_form.html"
    success_url = reverse_lazy("products:manage_categories")

    def form_valid(self, form):
        messages.success(self.request, _("Category updated successfully."))
        return super().form_valid(form)


class CategoryDeleteView(StaffRequiredMixin, DeleteView):
    model = Category
    template_name = "products/manage_category_confirm_delete.html"
    success_url = reverse_lazy("products:manage_categories")

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, _("Category deleted."))
        return super().delete(request, *args, **kwargs)


def brand_list(request):
    query = request.GET.get("q", "").strip()
    brands_qs = Brand.objects.filter(is_active=True).annotate(
        total_products=Count(
            "products",
            filter=Q(products__is_available=True),
            distinct=True,
        )
    )
    if query:
        brands_qs = brands_qs.filter(name__icontains=query)

    brands_qs = brands_qs.order_by("name")
    paginator = Paginator(brands_qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "brands": page_obj.object_list,
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
        "query": query,
        "query_string": _query_string_without_page(request),
    }
    return render(request, "products/brand_list.html", context)
