from django.urls import path
from .views import (
    ServiceListCreateView, ServiceDetailView,
    BusinessServicesView, MyServicesView
)

urlpatterns = [
    path('', ServiceListCreateView.as_view(), name='service-list-create'),
    path('my-services/', MyServicesView.as_view(), name='my-services'),
    path('<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),
    path('business/<slug:business_slug>/', BusinessServicesView.as_view(), name='business-services'),
]