from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from businesses.models import Business, Category
from .models import Service

User = get_user_model()


class ServiceTests(TestCase):
    """Test service creation and management"""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='owner@example.com',
            password='testpass123',
            full_name='Business Owner',
            user_type='business_owner'
        )
        self.category = Category.objects.create(
            name='Restaurant',
            slug='restaurant'
        )
        self.business = Business.objects.create(
            name='Test Business',
            slug='test-business',
            description='Test',
            category=self.category,
            owner=self.user,
            email='test@example.com',
            phone='1234567890',
            address='123 St',
            city='Lahore',
            state='Punjab',
            country='Pakistan',
            postal_code='54000'
        )
        self.client.force_authenticate(user=self.user)

    def test_create_service_success(self):
        """Test successful service creation"""
        data = {
            'business': self.business.id,
            'name': 'Pizza',
            'description': 'Delicious pizza',
            'service_type': 'product',
            'price': 1500,
            'is_available': True
        }
        response = self.client.post('/api/services/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Service.objects.count(), 1)

    def test_service_final_price_calculation(self):
        """Test final price calculation with discount"""
        service = Service.objects.create(
            business=self.business,
            name='Pizza',
            description='Test',
            price=1000,
            discount_price=800
        )
        self.assertEqual(service.final_price, 800)
        self.assertEqual(service.discount_percentage, 20)

    def test_list_services_by_business(self):
        """Test listing services for a specific business"""
        Service.objects.create(
            business=self.business,
            name='Service 1',
            description='Test',
            price=1000
        )
        response = self.client.get(f'/api/services/business/{self.business.slug}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)