from django.contrib import admin
from django.utils import timezone
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('customer', 'provider', 'service', 'appointment_date', 'appointment_time', 'status', 'created_at')
    list_filter = ('status', 'appointment_date', 'provider', 'created_at')
    search_fields = ('customer__username', 'provider__business_name', 'service__name')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'appointment_date'
    list_editable = ('status',)
    actions = ['mark_as_completed', 'mark_as_confirmed', 'cancel_appointments']
    
    def mark_as_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f'{updated} appointment(s) marked as completed.')
    mark_as_completed.short_description = 'Mark selected appointments as completed'
    
    def mark_as_confirmed(self, request, queryset):
        updated = queryset.update(status='confirmed')
        self.message_user(request, f'{updated} appointment(s) marked as confirmed.')
    mark_as_confirmed.short_description = 'Mark selected appointments as confirmed'
    
    def cancel_appointments(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated} appointment(s) cancelled.')
    cancel_appointments.short_description = 'Cancel selected appointments'
