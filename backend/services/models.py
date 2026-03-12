from django.db import models
from businesses.models import Business


class Service(models.Model):
    """Services/Products offered by businesses"""
    
    SERVICE_TYPE_CHOICES = (
        ('service', 'Service'),
        ('product', 'Product'),
    )
    
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='services'
    )
    
    name = models.CharField(max_length=255)
    description = models.TextField()
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES, default='service')
    
    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    # Duration (for services)
    duration_minutes = models.IntegerField(blank=True, null=True, help_text="Duration in minutes")
    
    # Availability
    is_available = models.BooleanField(default=True)
    stock_quantity = models.IntegerField(default=0, help_text="For products only")
    
    # Images
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.business.name} - {self.name}"
    
    @property
    def final_price(self):
        """Return discounted price if available, else regular price"""
        if self.discount_price:
            return self.discount_price
        return self.price
    
    @property
    def discount_percentage(self):
        """Calculate discount percentage"""
        if self.discount_price and self.discount_price < self.price:
            return int(((self.price - self.discount_price) / self.price) * 100)
        return 0