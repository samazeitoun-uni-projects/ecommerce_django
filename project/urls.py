from django.contrib import admin
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from ecommerce import views
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/register/', views.register),
    path('api/token/', obtain_auth_token),
    path('api/customers/', views.customers),
    path('api/customers/<int:pk>/', views.customers),
    path('api/addresses/', views.addresses),
    path('api/addresses/<int:pk>/', views.addresses),
    path('api/categories/', views.categories),
    path('api/categories/<int:pk>/', views.categories),
    path('api/brands/', views.brands),
    path('api/brands/<int:pk>/', views.brands),
    path('api/products/', views.products),
    path('api/products/<int:pk>/', views.products),
    path('api/product-variants/', views.product_variants),
    path('api/product-variants/<int:pk>/', views.product_variants),
    path('api/coupons/', views.coupons),
    path('api/coupons/<int:pk>/', views.coupons),
    path('api/carts/', views.carts),
    path('api/carts/<int:pk>/', views.carts),
    path('api/cart-items/', views.cart_items),
    path('api/cart-items/<int:pk>/', views.cart_items),
    path('api/orders/', views.orders),
    path('api/orders/<int:pk>/', views.orders),
    path('api/order-items/', views.order_items),
    path('api/order-items/<int:pk>/', views.order_items),
    path('api/payments/', views.payments),
    path('api/payments/<int:pk>/', views.payments),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]