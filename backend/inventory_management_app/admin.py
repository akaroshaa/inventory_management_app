from django.contrib import admin
from .models import Product


class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'quantity', 'price', 'mode_of_payment', 'expiry_date']

# Register your models here.
admin.site.register(Product, ProductAdmin)
