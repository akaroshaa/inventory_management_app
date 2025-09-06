from rest_framework import viewsets, status
from rest_framework.response import Response
from inventory_management_app.models import Product
from .serializers import ProductModelSerializer


class ProductViewSet(viewsets.ViewSet):
    # http_method_names = ['get', 'post', 'put', 'patch', 'delete']

    # >>>>>>>>>>>>>>>>>>>>>>> GET all records <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

    def list(self, request):
        products = Product.objects.all()
        native_types = ProductModelSerializer(instance=products, many=True)
        return Response(native_types.data)

    # >>>>>>>>>>>>>>>>>>>>>>> GET single record <<<<<<<<<<<<<<<<<<<<<<<<<<<<<

    def retrieve(self, request, pk=None):
        id = pk
        if id is not None:
            try:
                product = Product.objects.get(id=id)
            except:
                product = None
            if product is not None:
                native_type = ProductModelSerializer(instance=product)
                return Response(native_type.data)
            else:
                return Response({
                    "status": "Product not found!"
                }, status=status.HTTP_404_NOT_FOUND)
        products = Product.objects.all()
        native_types = ProductModelSerializer(instance=products, many=True)
        return Response(native_types.data)

    # >>>>>>>>>>>>>>>>>>>>>>> POST request <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

    def create(self, request):
        complex_type = ProductModelSerializer(data=request.data)
        if complex_type.is_valid():
            complex_type.save()
            return Response({
                "msg": "Product Created"
            })
        return Response(complex_type.errors)

    # >>>>>>>>>>>>>>>>>>>>>>> PUT request <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

    def update(self, request, pk):
        id = pk
        if id is not None:
            try:
                product = Product.objects.get(id=id)
            except:
                product = None
            if product is not None:
                complex_type = ProductModelSerializer(instance=product, data=request.data)
                if complex_type.is_valid():
                    complex_type.save()
                    return Response({
                        "msg": "Product Updated"
                    })
            return Response({
                "error": "Product not found!"
            }, status=status.HTTP_404_NOT_FOUND)
        return Response({
            "error": "Please provide a valid ID!"
        }, status=status.HTTP_404_NOT_FOUND)

    # >>>>>>>>>>>>>>>>>>>>>>> Partial Update request <<<<<<<<<<<<<<<<<<<<<<<<<<

    def partial_update(self, request, pk):
        id = pk
        if id is not None:
            try:
                product = Product.objects.get(id=id)
            except:
                product = None
            if product is not None:
                complex_type = ProductModelSerializer(instance=product, data=request.data, partial=True)
                if complex_type.is_valid():
                    complex_type.save()
                    return Response({
                        "msg": "Product Partially Updated"
                    })
            return Response({
                "error": "Product not found!"
            }, status=status.HTTP_404_NOT_FOUND)
        return Response({
            "error": "Please provide a valid ID!"
        }, status=status.HTTP_404_NOT_FOUND)

    # >>>>>>>>>>>>>>>>>>>>>>> DELETE request <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

    def destroy(self, request, pk):
        id = pk
        if id is not None:
            try:
                product = Product.objects.get(id=id)
            except:
                product = None
            if product is not None:
                product.delete()
                return Response({
                    "msg": "Product Deleted!"
                })
            return Response({
                "msg": "Product not found!"
            }, status=status.HTTP_404_NOT_FOUND)
        return Response({
            "msg": "Please provide a valid ID!"
        }, status=status.HTTP_404_NOT_FOUND)