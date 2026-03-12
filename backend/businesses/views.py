from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Count, Sum, Avg, Q
from datetime import datetime, timedelta

from .models import Category, Business, BusinessImage
from .serializers import (
    CategorySerializer, BusinessListSerializer,
    BusinessDetailSerializer, BusinessCreateUpdateSerializer,
    BusinessImageSerializer
)
from bookings.models import Booking


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Custom permission to only allow owners to edit their business"""
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user


class CategoryListView(generics.ListAPIView):
    """List all categories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class BusinessListCreateView(generics.ListCreateAPIView):
    """List all businesses or create new business"""
    queryset = Business.objects.filter(is_active=True)
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'city', 'state', 'is_verified']
    search_fields = ['name', 'description', 'city', 'state']
    ordering_fields = ['created_at', 'name']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BusinessCreateUpdateSerializer
        return BusinessListSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class BusinessDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a business"""
    queryset = Business.objects.all()
    permission_classes = [IsOwnerOrReadOnly]
    lookup_field = 'slug'
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BusinessCreateUpdateSerializer
        return BusinessDetailSerializer


class MyBusinessesView(generics.ListAPIView):
    """List current user's businesses"""
    serializer_class = BusinessListSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Business.objects.filter(owner=self.request.user)


class BusinessImageUploadView(generics.CreateAPIView):
    """Upload additional images to business gallery"""
    serializer_class = BusinessImageSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        business_id = self.kwargs.get('business_id')
        try:
            business = Business.objects.get(id=business_id, owner=self.request.user)
            serializer.save(business=business)
        except Business.DoesNotExist:
            return Response(
                {"error": "Business not found or you don't have permission."},
                status=status.HTTP_404_NOT_FOUND
            )


class DashboardAnalyticsView(APIView):
    """Dashboard analytics for business owners"""
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        user = request.user
        user_businesses = Business.objects.filter(owner=user)
        
        if not user_businesses.exists():
            return Response({
                "message": "You don't have any businesses yet."
            }, status=status.HTTP_200_OK)
        
        # Get all bookings for user's businesses
        all_bookings = Booking.objects.filter(
            service__business__in=user_businesses
        )
        
        # Total statistics
        total_businesses = user_businesses.count()
        total_services = sum([business.services.count() for business in user_businesses])
        total_bookings = all_bookings.count()
        total_revenue = all_bookings.filter(
            payment_status='paid'
        ).aggregate(Sum('total_price'))['total_price__sum'] or 0
        
        # This month's statistics
        today = datetime.now()
        first_day_of_month = today.replace(day=1)
        month_bookings = all_bookings.filter(
            created_at__gte=first_day_of_month
        )
        month_revenue = month_bookings.filter(
            payment_status='paid'
        ).aggregate(Sum('total_price'))['total_price__sum'] or 0
        
        # Booking status breakdown
        status_breakdown = all_bookings.values('status').annotate(
            count=Count('id')
        )
        
        # Recent bookings
        recent_bookings = all_bookings.order_by('-created_at')[:5]
        from bookings.serializers import BookingListSerializer
        recent_bookings_data = BookingListSerializer(recent_bookings, many=True).data
        
        # Popular services
        from services.models import Service
        popular_services = Service.objects.filter(
            business__in=user_businesses
        ).annotate(
            booking_count=Count('bookings')
        ).order_by('-booking_count')[:5]
        from services.serializers import ServiceListSerializer
        popular_services_data = ServiceListSerializer(popular_services, many=True).data
        
        data = {
            "overview": {
                "total_businesses": total_businesses,
                "total_services": total_services,
                "total_bookings": total_bookings,
                "total_revenue": float(total_revenue),
            },
            "this_month": {
                "bookings": month_bookings.count(),
                "revenue": float(month_revenue),
            },
            "booking_status": list(status_breakdown),
            "recent_bookings": recent_bookings_data,
            "popular_services": popular_services_data,
        }
        
        return Response(data, status=status.HTTP_200_OK)