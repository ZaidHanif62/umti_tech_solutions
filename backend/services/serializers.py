from rest_framework import serializers
from .models import Service
from businesses.models import Business


class ServiceListSerializer(serializers.ModelSerializer):
    """Serializer for service list"""
    
    business_name = serializers.CharField(source='business.name', read_only=True)
    final_price = serializers.ReadOnlyField()
    discount_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Service
        fields = [
            'id', 'business', 'business_name', 'name', 'description',
            'service_type', 'price', 'discount_price', 'final_price',
            'discount_percentage', 'duration_minutes', 'is_available',
            'image', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class ServiceDetailSerializer(serializers.ModelSerializer):
    """Serializer for service details"""
    
    business_name = serializers.CharField(source='business.name', read_only=True)
    business_slug = serializers.CharField(source='business.slug', read_only=True)
    final_price = serializers.ReadOnlyField()
    discount_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Service
        fields = [
            'id', 'business', 'business_name', 'business_slug', 'name',
            'description', 'service_type', 'price', 'discount_price',
            'final_price', 'discount_percentage', 'duration_minutes',
            'is_available', 'stock_quantity', 'image', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ServiceCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating services"""
    
    class Meta:
        model = Service
        fields = [
            'business', 'name', 'description', 'service_type', 'price',
            'discount_price', 'duration_minutes', 'is_available',
            'stock_quantity', 'image'
        ]
    
    def validate_business(self, value):
        """Ensure user owns the business"""
        request = self.context.get('request')
        if value.owner != request.user:
            raise serializers.ValidationError("You can only add services to your own business.")
        return value