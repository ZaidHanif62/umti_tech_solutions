from rest_framework import serializers
from .models import Category, Business, BusinessImage
from django.contrib.auth import get_user_model

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for categories"""
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'icon', 'created_at']
        read_only_fields = ['id', 'slug', 'created_at']


class BusinessImageSerializer(serializers.ModelSerializer):
    """Serializer for business images"""
    
    class Meta:
        model = BusinessImage
        fields = ['id', 'image', 'caption', 'created_at']
        read_only_fields = ['id', 'created_at']


class BusinessListSerializer(serializers.ModelSerializer):
    """Serializer for business list (marketplace)"""
    
    category_name = serializers.CharField(source='category.name', read_only=True)
    owner_name = serializers.CharField(source='owner.full_name', read_only=True)
    average_rating = serializers.ReadOnlyField()
    total_reviews = serializers.ReadOnlyField()
    
    class Meta:
        model = Business
        fields = [
            'id', 'name', 'slug', 'description', 'category', 'category_name',
            'owner', 'owner_name', 'logo', 'city', 'state', 'country',
            'average_rating', 'total_reviews', 'is_verified', 'created_at'
        ]
        read_only_fields = ['id', 'slug', 'owner', 'created_at']


class BusinessDetailSerializer(serializers.ModelSerializer):
    """Serializer for business details"""
    
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )
    owner_name = serializers.CharField(source='owner.full_name', read_only=True)
    owner_email = serializers.CharField(source='owner.email', read_only=True)
    images = BusinessImageSerializer(many=True, read_only=True)
    average_rating = serializers.ReadOnlyField()
    total_reviews = serializers.ReadOnlyField()
    
    class Meta:
        model = Business
        fields = [
            'id', 'name', 'slug', 'description', 'category', 'category_id',
            'owner', 'owner_name', 'owner_email', 'email', 'phone', 'website',
            'address', 'city', 'state', 'country', 'postal_code',
            'latitude', 'longitude', 'opening_time', 'closing_time', 'is_open_24_7',
            'logo', 'cover_image', 'images', 'is_verified', 'is_active',
            'average_rating', 'total_reviews', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'slug', 'owner', 'is_verified', 'created_at', 'updated_at']


class BusinessCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating business"""
    
    class Meta:
        model = Business
        fields = [
            'name', 'description', 'category', 'email', 'phone', 'website',
            'address', 'city', 'state', 'country', 'postal_code',
            'latitude', 'longitude', 'opening_time', 'closing_time', 'is_open_24_7',
            'logo', 'cover_image'
        ]
    
    def create(self, validated_data):
        # Set the owner to the current user
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)