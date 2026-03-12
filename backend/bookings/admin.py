from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['customer', 'service', 'booking_date', 'booking_time', 'status', 'payment_status', 'total_price', 'created_at']
    list_filter = ['status', 'payment_status', 'booking_date']
    search_fields = ['customer__email', 'service__name', 'service__business__name']
    date_hierarchy = 'booking_date'
    
    fieldsets = (
        ('Booking Information', {
            'fields': ('customer', 'service', 'booking_date', 'booking_time', 'quantity')
        }),
        ('Status', {
            'fields': ('status', 'payment_status')
        }),
        ('Pricing', {
            'fields': ('total_price',)
        }),
        ('Notes', {
            'fields': ('customer_notes', 'business_notes')
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']