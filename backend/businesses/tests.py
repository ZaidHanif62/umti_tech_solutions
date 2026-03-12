from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import Business, Category

User = get_user_model()


class BusinessTests(TestCase):
    """Test business creation and management"""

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
        self.client.force_authenticate(user=self.user)

    def test_create_business_success(self):
        """Test successful business creation"""
        data = {
            'name': 'Test Restaurant',
            'description': 'A great restaurant',
            'category': self.category.id,
            'email': 'restaurant@example.com',
            'phone': '1234567890',
            'address': '123 Main St',
            'city': 'Lahore',
            'state': 'Punjab',
            'country': 'Pakistan',
            'postal_code': '54000'
        }
        response = self.client.post('/api/businesses/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Business.objects.count(), 1)
        self.assertEqual(Business.objects.first().owner, self.user)

    def test_list_businesses(self):
        """Test listing all businesses"""
        Business.objects.create(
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
        response = self.client.get('/api/businesses/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_business_unauthorized(self):
        """Test business creation fails without authentication"""
        self.client.force_authenticate(user=None)
        data = {
            'name': 'Test Restaurant',
            'category': self.category.id
        }
        response = self.client.post('/api/businesses/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)