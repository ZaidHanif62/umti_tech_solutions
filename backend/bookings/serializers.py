from rest_framework import serializers
from .models import Booking
from services.models import Service
from django.utils import timezone


class BookingListSerializer(serializers.ModelSerializer):
    """Serializer for booking list"""
    
    customer_name = serializers.CharField(source='customer.full_name', read_only=True)
    customer_email = serializers.CharField(source='customer.email', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    business_name = serializers.CharField(source='service.business.name', read_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'customer', 'customer_name', 'customer_email',
            'service', 'service_name', 'business_name',
            'booking_date', 'booking_time', 'quantity', 'status',
            'payment_status', 'total_price', 'created_at'
        ]
        read_only_fields = ['id', 'customer', 'total_price', 'created_at']


class BookingDetailSerializer(serializers.ModelSerializer):
    """Serializer for booking details"""
    
    customer_name = serializers.CharField(source='customer.full_name', read_only=True)
    customer_email = serializers.CharField(source='customer.email', read_only=True)
    customer_phone = serializers.CharField(source='customer.phone_number', read_only=True)
    service_name = serializers.CharField(source='service.name', read_only=True)
    business_name = serializers.CharField(source='service.business.name', read_only=True)
    business_phone = serializers.CharField(source='service.business.phone', read_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'customer', 'customer_name', 'customer_email', 'customer_phone',
            'service', 'service_name', 'business_name', 'business_phone',
            'booking_date', 'booking_time', 'quantity', 'status',
            'payment_status', 'total_price', 'customer_notes',
            'business_notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'customer', 'total_price', 'created_at', 'updated_at']


class BookingCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating bookings"""
    
    class Meta:
        model = Booking
        fields = [
            'service', 'booking_date', 'booking_time',
            'quantity', 'customer_notes'
        ]
    
    def validate_booking_date(self, value):
        """Ensure booking date is not in the past"""
        if value < timezone.now().date():
            raise serializers.ValidationError("Booking date cannot be in the past.")
        return value
    
    def validate_service(self, value):
        """Ensure service is available"""
        if not value.is_available:
            raise serializers.ValidationError("This service is not available.")
        return value
    
    def create(self, validated_data):
        # Set customer to current user
        validated_data['customer'] = self.context['request'].user
        # Calculate total price
        service = validated_data['service']
        quantity = validated_data.get('quantity', 1)
        validated_data['total_price'] = service.final_price * quantity
        return super().create(validated_data)


class BookingUpdateStatusSerializer(serializers.ModelSerializer):
    """Serializer for updating booking status (business owner only)"""
    
    class Meta:
        model = Booking
        fields = ['status', 'payment_status', 'business_notes']