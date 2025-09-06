from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('inventory_management_app.api.urls')),
    path('', include('inventory_management_app.urls')),
]
