from django.urls import path
from .views import (
    ReviewListCreateView, ReviewDetailView,
    BusinessReviewsView, MyReviewsView
)

urlpatterns = [
    path('', ReviewListCreateView.as_view(), name='review-list-create'),
    path('my-reviews/', MyReviewsView.as_view(), name='my-reviews'),
    path('<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),
    path('business/<slug:business_slug>/', BusinessReviewsView.as_view(), name='business-reviews'),
]