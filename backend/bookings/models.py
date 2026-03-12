from django.db import models
from django.conf import settings
from services.models import Service


class Booking(models.Model):
    """Customer bookings for services"""
    
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    
    PAYMENT_STATUS_CHOICES = (
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('refunded', 'Refunded'),
    )
    
    # Relationships
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    
    # Booking Details
    booking_date = models.DateField()
    booking_time = models.TimeField()
    quantity = models.IntegerField(default=1)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='unpaid')
    
    # Pricing
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Additional Information
    customer_notes = models.TextField(blank=True, null=True)
    business_notes = models.TextField(blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Booking'
        verbose_name_plural = 'Bookings'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.customer.email} - {self.service.name} - {self.booking_date}"
    
    def save(self, *args, **kwargs):
        # Auto-calculate total price if not set
        if not self.total_price:
            self.total_price = self.service.final_price * self.quantity
        super().save(*args, **kwargs)