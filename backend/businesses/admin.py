from django.contrib import admin
from .models import Category, Business, BusinessImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


class BusinessImageInline(admin.TabularInline):
    model = BusinessImage
    extra = 1


@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'category', 'city', 'is_verified', 'is_active', 'created_at']
    list_filter = ['category', 'is_verified', 'is_active', 'city']
    search_fields = ['name', 'owner__email', 'city']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [BusinessImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('owner', 'category', 'name', 'slug', 'description')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'website')
        }),
        ('Location', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code', 'latitude', 'longitude')
        }),
        ('Business Hours', {
            'fields': ('opening_time', 'closing_time', 'is_open_24_7')
        }),
        ('Images', {
            'fields': ('logo', 'cover_image')
        }),
        ('Status', {
            'fields': ('is_verified', 'is_active')
        }),
    )


@admin.register(BusinessImage)
class BusinessImageAdmin(admin.ModelAdmin):
    list_display = ['business', 'caption', 'created_at']
    search_fields = ['business__name', 'caption']