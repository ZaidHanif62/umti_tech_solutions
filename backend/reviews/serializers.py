from rest_framework import serializers
from .models import Review
from businesses.models import Business


class ReviewSerializer(serializers.ModelSerializer):
    """Serializer for reviews"""
    
    customer_name = serializers.CharField(source='customer.full_name', read_only=True)
    customer_email = serializers.CharField(source='customer.email', read_only=True)
    business_name = serializers.CharField(source='business.name', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'business', 'business_name', 'customer',
            'customer_name', 'customer_email', 'rating',
            'comment', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'customer', 'created_at', 'updated_at']
    
    def validate_rating(self, value):
        """Ensure rating is between 1 and 5"""
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value
    
    def create(self, validated_data):
        # Set customer to current user
        validated_data['customer'] = self.context['request'].user
        return super().create(validated_data)


class ReviewCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating reviews"""
    
    class Meta:
        model = Review
        fields = ['business', 'rating', 'comment']
    
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value