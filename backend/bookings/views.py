from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Booking
from .serializers import (
    BookingListSerializer, BookingDetailSerializer,
    BookingCreateSerializer, BookingUpdateStatusSerializer
)
from businesses.models import Business


class IsCustomerOrBusinessOwner(permissions.BasePermission):
    """Permission for booking access"""
    
    def has_object_permission(self, request, view, obj):
        # Customer can view their own bookings
        if obj.customer == request.user:
            return True
        # Business owner can view bookings for their services
        if obj.service.business.owner == request.user:
            return True
        return False


class BookingListCreateView(generics.ListCreateAPIView):
    """List all bookings or create new booking"""
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'payment_status', 'booking_date']
    ordering_fields = ['booking_date', 'created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        user = self.request.user
        # Get bookings where user is customer OR business owner
        user_businesses = Business.objects.filter(owner=user)
        return Booking.objects.filter(
            customer=user
        ) | Booking.objects.filter(
            service__business__in=user_businesses
        )
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BookingCreateSerializer
        return BookingListSerializer


class BookingDetailView(generics.RetrieveUpdateAPIView):
    """Retrieve or update a booking"""
    queryset = Booking.objects.all()
    permission_classes = [IsCustomerOrBusinessOwner]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            # Check if user is business owner
            booking = self.get_object()
            if booking.service.business.owner == self.request.user:
                return BookingUpdateStatusSerializer
            return BookingDetailSerializer
        return BookingDetailSerializer


class MyBookingsView(generics.ListAPIView):
    """List current user's bookings as customer"""
    serializer_class = BookingListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'payment_status']
    ordering = ['-booking_date']
    
    def get_queryset(self):
        return Booking.objects.filter(customer=self.request.user)


class BusinessBookingsView(generics.ListAPIView):
    """List bookings for user's businesses"""
    serializer_class = BookingListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'payment_status', 'booking_date']
    ordering = ['-booking_date']
    
    def get_queryset(self):
        user_businesses = Business.objects.filter(owner=self.request.user)
        return Booking.objects.filter(service__business__in=user_businesses)