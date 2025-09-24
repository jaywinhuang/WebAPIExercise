from rest_framework import serializers
from .models import Products, Reviews

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reviews
        fields = ['id', 'product', 'title', 'description', 'created_at', 'updated_at', 'like_count']