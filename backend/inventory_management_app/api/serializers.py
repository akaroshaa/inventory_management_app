from rest_framework import serializers
from inventory_management_app.models import Product

class ProductModelSerializer(serializers.ModelSerializer):
    class Meta:
       model = Product
       fields = "__all__"
