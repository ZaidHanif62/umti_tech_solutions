from django.urls import path
from .views import (
    BookingListCreateView, BookingDetailView,
    MyBookingsView, BusinessBookingsView
)

urlpatterns = [
    path('', BookingListCreateView.as_view(), name='booking-list-create'),
    path('my-bookings/', MyBookingsView.as_view(), name='my-bookings'),
    path('business-bookings/', BusinessBookingsView.as_view(), name='business-bookings'),
    path('<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
]