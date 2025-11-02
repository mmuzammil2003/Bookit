from django.contrib import admin
from .models import ServiceProvider, Service


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'category', 'city', 'is_verified', 'is_active', 'created_at')
    list_filter = ('category', 'is_verified', 'is_active', 'city')
    search_fields = ('business_name', 'category', 'city', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'business_name', 'description', 'category', 'profile_image')
        }),
        ('Contact Information', {
            'fields': ('address', 'city', 'state', 'zip_code', 'phone', 'email')
        }),
        ('Status', {
            'fields': ('is_verified', 'is_active')
        }),
        ('Working Hours', {
            'fields': (
                ('monday_start', 'monday_end'),
                ('tuesday_start', 'tuesday_end'),
                ('wednesday_start', 'wednesday_end'),
                ('thursday_start', 'thursday_end'),
                ('friday_start', 'friday_end'),
                ('saturday_start', 'saturday_end'),
                ('sunday_start', 'sunday_end'),
            )
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'duration', 'price', 'is_active')
    list_filter = ('is_active', 'provider__category', 'provider')
    search_fields = ('name', 'description', 'provider__business_name')
