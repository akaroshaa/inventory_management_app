from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


inventory_management_app_router = DefaultRouter()
inventory_management_app_router.register("products", views.ProductViewSet, basename="product")

urlpatterns = [
    path('', include(inventory_management_app_router.urls)),
]