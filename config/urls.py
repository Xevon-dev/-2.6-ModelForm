from django.urls import path

from library.views import ProductCreateUpdateView, ProductListView


urlpatterns = [
    path("", ProductListView.as_view(), name="product-list"),
    path("products/add/", ProductCreateUpdateView.as_view(), name="product-add"),
    path(
        "products/<int:pk>/edit/",
        ProductCreateUpdateView.as_view(),
        name="product-edit",
    ),
]
