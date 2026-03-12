from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from businesses.models import Business, Category
from services.models import Service
from .models import Booking
from datetime import date, time

User = get_user_model()


class BookingTests(TestCase):
    """Test booking creation and management"""

    def setUp(self):
        self.client = APIClient()
        
        # Create business owner
        self.owner = User.objects.create_user(
            email='owner@example.com',
            password='testpass123',
            full_name='Owner',
            user_type='business_owner'
        )
        
        # Create customer
        self.customer = User.objects.create_user(
            email='customer@example.com',
            password='testpass123',
            full_name='Customer',
            user_type='customer'
        )
        
        # Create business and service
        self.category = Category.objects.create(name='Test', slug='test')
        self.business = Business.objects.create(
            name='Test Business',
            slug='test-business',
            description='Test',
            category=self.category,
            owner=self.owner,
            email='test@example.com',
            phone='1234567890',
            address='123 St',
            city='Lahore',
            state='Punjab',
            country='Pakistan',
            postal_code='54000'
        )
        self.service = Service.objects.create(
            business=self.business,
            name='Test Service',
            description='Test',
            price=1000
        )

    def test_create_booking_success(self):
        """Test successful booking creation"""
        self.client.force_authenticate(user=self.customer)
        data = {
            'service': self.service.id,
            'booking_date': '2026-12-31',
            'booking_time': '14:00',
            'quantity': 2,
            'customer_notes': 'Test booking'
        }
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
        
        booking = Booking.objects.first()
        self.assertEqual(booking.total_price, 2000)  # 1000 * 2

    def test_booking_requires_authentication(self):
        """Test booking creation requires authentication"""
        data = {
            'service': self.service.id,
            'booking_date': '2026-12-31',
            'booking_time': '14:00'
        }
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)