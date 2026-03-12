from rest_framework import generics, permissions, filters, status
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Service
from .serializers import (
    ServiceListSerializer, ServiceDetailSerializer,
    ServiceCreateUpdateSerializer
)
from businesses.models import Business


class IsBusinessOwnerOrReadOnly(permissions.BasePermission):
    """Custom permission to only allow business owners to edit their services"""
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.business.owner == request.user


class ServiceListCreateView(generics.ListCreateAPIView):
    """List all services or create new service"""
    queryset = Service.objects.filter(is_available=True)
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['business', 'service_type', 'is_available']
    search_fields = ['name', 'description', 'business__name']
    ordering_fields = ['price', 'created_at', 'name']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ServiceCreateUpdateSerializer
        return ServiceListSerializer


class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a service"""
    queryset = Service.objects.all()
    permission_classes = [IsBusinessOwnerOrReadOnly]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ServiceCreateUpdateSerializer
        return ServiceDetailSerializer


class BusinessServicesView(generics.ListAPIView):
    """List all services for a specific business"""
    serializer_class = ServiceListSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        business_slug = self.kwargs.get('business_slug')
        return Service.objects.filter(
            business__slug=business_slug,
            is_available=True
        )


class MyServicesView(generics.ListAPIView):
    """List current user's services (from all their businesses)"""
    serializer_class = ServiceListSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user_businesses = Business.objects.filter(owner=self.request.user)
        return Service.objects.filter(business__in=user_businesses)