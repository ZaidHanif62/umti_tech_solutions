from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['customer', 'business', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['customer__email', 'business__name', 'comment']
    
    fieldsets = (
        ('Review Information', {
            'fields': ('business', 'customer', 'rating', 'comment')
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']