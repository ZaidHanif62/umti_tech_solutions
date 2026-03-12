from django.contrib import admin
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'business', 'service_type', 'price', 'discount_price', 'is_available', 'created_at']
    list_filter = ['service_type', 'is_available', 'business__category']
    search_fields = ['name', 'business__name', 'description']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('business', 'name', 'description', 'service_type')
        }),
        ('Pricing', {
            'fields': ('price', 'discount_price')
        }),
        ('Details', {
            'fields': ('duration_minutes', 'stock_quantity', 'is_available')
        }),
        ('Image', {
            'fields': ('image',)
        }),
    )