from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("category/<slug:slug>/", views.category_view, name="category"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("add-to-cart/<int:pk>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.cart_view, name="cart"),
    path("update-cart/", views.update_cart, name="update_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.orders_view, name="orders"),
    # admin dashboard
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/users/", views.admin_users, name="admin_users"),
    path("dashboard/products/", views.admin_products, name="admin_products"),
    path("dashboard/orders/", views.admin_orders, name="admin_orders"),
    path("dashboard/products/create/", views.create_product, name="create_product"),
]
