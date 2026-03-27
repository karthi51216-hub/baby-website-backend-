

from rest_framework import serializers
from .models import Product, ProductImage, Review, Category


# ✅ Product Image Serializer
class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'is_primary']


# ✅ Review Serializer
class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user_name', 'rating', 'comment', 'created_at']
        read_only_fields = ['created_at']


# ✅ Product List Serializer (MAIN FIX)
class ProductListSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'category', 'price', 'original_price',
            'discount_percent', 'image',
            'is_featured', 'is_new', 'in_stock',
        ]

    def get_image(self, obj):
        if obj.image:
            return obj.image.url
        return None


# ✅ Product Detail Serializer
class ProductDetailSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    images = ProductImageSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'category', 'price', 'original_price',
            'discount_percent', 'image', 'images', 'stock', 'in_stock',
            'rating', 'reviews_count', 'is_featured', 'is_new',
            'specifications', 'reviews', 'created_at',
        ]

    def get_image(self, obj):
        if obj.image:
            return obj.image.url
        return None


# ✅ Category Serializer
class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'image', 'product_count']

    def get_product_count(self, obj):
        return Product.objects.filter(category=obj.name, is_active=True).count()