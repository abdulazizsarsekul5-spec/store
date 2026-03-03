from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    path("shop/", views.shop, name="shop"),
    path("brands/", views.brand_list, name="brands"),
    path("single/", views.single, name="single"),
    path("single/<slug:slug>/", views.single, name="single_detail"),
    path("single/<slug:slug>/review/", views.review_create, name="review_create"),
    path("autocomplete/", views.autocomplete, name="autocomplete"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path("wishlist/<slug:slug>/add/", views.wishlist_add, name="wishlist_add"),
    path("wishlist/<slug:slug>/remove/", views.wishlist_remove, name="wishlist_remove"),
    path("manage/products/", views.ProductManageListView.as_view(), name="manage_list"),
    path("manage/products/create/", views.ProductCreateView.as_view(), name="manage_create"),
    path("manage/products/<int:pk>/edit/", views.ProductUpdateView.as_view(), name="manage_edit"),
    path("manage/products/<int:pk>/delete/", views.ProductDeleteView.as_view(), name="manage_delete"),
    path("manage/brands/", views.BrandManageListView.as_view(), name="manage_brands"),
    path("manage/brands/create/", views.BrandCreateView.as_view(), name="manage_brand_create"),
    path("manage/brands/<int:pk>/edit/", views.BrandUpdateView.as_view(), name="manage_brand_edit"),
    path("manage/brands/<int:pk>/delete/", views.BrandDeleteView.as_view(), name="manage_brand_delete"),
    path("manage/categories/", views.CategoryManageListView.as_view(), name="manage_categories"),
    path("manage/categories/create/", views.CategoryCreateView.as_view(), name="manage_category_create"),
    path("manage/categories/<int:pk>/edit/", views.CategoryUpdateView.as_view(), name="manage_category_edit"),
    path("manage/categories/<int:pk>/delete/", views.CategoryDeleteView.as_view(), name="manage_category_delete"),
]
