from django.contrib.auth import get_user_model
from businesses.models import Category, Business
from services.models import Service
from bookings.models import Booking
from reviews.models import Review
from datetime import datetime, timedelta

User = get_user_model()

print("Creating sample data...")

# Create users
customer1, created = User.objects.get_or_create(
    email='customer@test.com',
    defaults={
        'full_name': 'John Customer',
        'user_type': 'customer'
    }
)
if created:
    customer1.set_password('password123')
    customer1.save()
    print("✓ Created customer user")

owner1, created = User.objects.get_or_create(
    email='owner@test.com',
    defaults={
        'full_name': 'Business Owner',
        'user_type': 'business_owner'
    }
)
if created:
    owner1.set_password('password123')
    owner1.save()
    print("✓ Created business owner user")

# Create categories
categories_data = [
    {'name': 'Restaurant', 'description': 'Food and dining services'},
    {'name': 'Salon & Spa', 'description': 'Beauty and wellness services'},
    {'name': 'Plumbing', 'description': 'Plumbing and repair services'},
]

for cat_data in categories_data:
    Category.objects.get_or_create(name=cat_data['name'], defaults=cat_data)

print(f"✓ Created {len(categories_data)} categories")

# Create businesses
restaurant_cat = Category.objects.get(name='Restaurant')
salon_cat = Category.objects.get(name='Salon & Spa')

business1, _ = Business.objects.get_or_create(
    slug='taste-of-italy',
    defaults={
        'owner': owner1,
        'category': restaurant_cat,
        'name': 'Taste of Italy',
        'description': 'Authentic Italian cuisine',
        'email': 'info@tasteofitaly.com',
        'phone': '+92-300-1234567',
        'address': '123 Main Street',
        'city': 'Lahore',
        'state': 'Punjab',
        'postal_code': '54000',
    }
)

Service.objects.get_or_create(
    business=business1,
    name='Margherita Pizza',
    defaults={
        'description': 'Classic Italian pizza',
        'service_type': 'product',
        'price': 1200,
    }
)

print("✓ Created business and service")
print("\n✅ Sample data created!")
print("Customer: customer@test.com, Password: password123")
print("Owner: owner@test.com, Password: password123")