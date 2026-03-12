from django.urls import path
from .views import (
    CategoryListView, BusinessListCreateView, BusinessDetailView,
    MyBusinessesView, BusinessImageUploadView, DashboardAnalyticsView
)

urlpatterns = [
    # Categories
    path('categories/', CategoryListView.as_view(), name='category-list'),
    
    # Businesses
    path('', BusinessListCreateView.as_view(), name='business-list-create'),
    path('my-businesses/', MyBusinessesView.as_view(), name='my-businesses'),
    path('analytics/', DashboardAnalyticsView.as_view(), name='dashboard-analytics'),
    path('<slug:slug>/', BusinessDetailView.as_view(), name='business-detail'),
    path('<int:business_id>/images/', BusinessImageUploadView.as_view(), name='business-image-upload'),
]