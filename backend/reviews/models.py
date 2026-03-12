from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from businesses.models import Business


class Review(models.Model):
    """Customer reviews and ratings for businesses"""
    
    business = models.ForeignKey(
        Business,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5 stars"
    )
    comment = models.TextField()
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Review'
        verbose_name_plural = 'Reviews'
        ordering = ['-created_at']
        unique_together = ['business', 'customer']  # One review per customer per business
    
    def __str__(self):
        return f"{self.customer.email} - {self.business.name} - {self.rating} stars"