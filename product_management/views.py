from django.shortcuts import render
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Products, Reviews, Likes
from .serializers import ProductSerializer, ReviewSerializer


# Create your views here.
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Reviews.objects.all().order_by('-created_at')
    serializer_class = ReviewSerializer
    lookup_field = 'id'
    lookup_url_kwarg = 'review_id'

    @action(detail=True, method=['post'])
    def like(self, request, product_id=None, review_id=None):
        review = self.get_object()
        user = request.user

        like, created = Likes.objects.get_or_create(
            review=review,
            user=user
        )
        if not created:
            like.delete()

        serializer = self.get_serializer(review, context={'request': request})
        return Response(serializer.data, status=status.HTTP_200_OK)