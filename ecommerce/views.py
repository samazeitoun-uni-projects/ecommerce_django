from django.db.models import ProtectedError
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response

from .models import (
    Customer, Address, Category, Brand, Product, ProductVariant,
    Coupon, Cart, CartItem, Order, OrderItem, Payment)

from .serializers import (
    CustomerSerializer, AddressSerializer, CategorySerializer,
    BrandSerializer, ProductSerializer, ProductVariantSerializer,
    CouponSerializer, CartSerializer, CartItemSerializer,
    OrderSerializer, OrderItemSerializer, PaymentSerializer,
    RegisterSerializer)


def not_found():
    return Response({'error': 'Object not found'}, status=status.HTTP_404_NOT_FOUND)


def handle_crud(request, model, serializer_class, pk=None):
    if request.method == 'GET':

        if pk is not None:
            try:
                obj = model.objects.get(pk=pk)
            except model.DoesNotExist:
                return not_found()
            return Response(serializer_class(obj).data)

        objects = model.objects.all()
        return Response(serializer_class(objects, many=True).data)

    if request.method == 'POST':
        if pk is not None:
            return Response(
                {'error': 'POST is only allowed on the collection URL'},
                status=status.HTTP_400_BAD_REQUEST)

        serializer = serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if pk is None:
        return Response(
            {'error': f'{request.method} needs an id in the URL, e.g. /<id>/'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        obj = model.objects.get(pk=pk)
    except model.DoesNotExist:
        return not_found()

    if request.method == 'PUT':
        serializer = serializer_class(obj, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        try:
            obj.delete()
        except ProtectedError:
            return Response(
                {'error': 'Cannot delete: other records still depend on this object.'},
                status=status.HTTP_409_CONFLICT
            )
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():
        customer = serializer.save()
        return Response(
            {'token': customer.user.auth_token.key, 'customer': serializer.data},
            status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def customers(request, pk=None):
    return handle_crud(request, Customer, CustomerSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def addresses(request, pk=None):
    return handle_crud(request, Address, AddressSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def categories(request, pk=None):
    return handle_crud(request, Category, CategorySerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def brands(request, pk=None):
    return handle_crud(request, Brand, BrandSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def products(request, pk=None):
    return handle_crud(request, Product, ProductSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def product_variants(request, pk=None):
    return handle_crud(request, ProductVariant, ProductVariantSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def coupons(request, pk=None):
    return handle_crud(request, Coupon, CouponSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def carts(request, pk=None):
    return handle_crud(request, Cart, CartSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def cart_items(request, pk=None):
    return handle_crud(request, CartItem, CartItemSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def orders(request, pk=None):
    return handle_crud(request, Order, OrderSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def order_items(request, pk=None):
    return handle_crud(request, OrderItem, OrderItemSerializer, pk)


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def payments(request, pk=None):
    return handle_crud(request, Payment, PaymentSerializer, pk)