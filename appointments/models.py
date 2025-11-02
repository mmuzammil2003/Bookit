from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator

User = get_user_model()


class Appointment(models.Model):
    """Appointment booking model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='customer_appointments', limit_choices_to={'role': 'customer'})
    provider = models.ForeignKey('services.ServiceProvider', on_delete=models.CASCADE, related_name='provider_appointments')
    service = models.ForeignKey('services.Service', on_delete=models.CASCADE, related_name='service_appointments')
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-appointment_date', '-appointment_time']
        unique_together = ['provider', 'appointment_date', 'appointment_time']
    
    def __str__(self):
        return f"{self.customer.username} - {self.provider.business_name} - {self.appointment_date}"
    
    def can_be_cancelled(self):
        """Check if appointment can be cancelled"""
        from django.utils import timezone
        from datetime import datetime, timedelta
        
        # Combine date and time
        appointment_datetime = datetime.combine(self.appointment_date, self.appointment_time)
        
        # Make it timezone-aware if settings.USE_TZ is True
        if timezone.is_naive(appointment_datetime):
            appointment_datetime = timezone.make_aware(appointment_datetime)
        
        # Compare with current time (both should be aware now)
        return appointment_datetime > (timezone.now() + timedelta(hours=24))
    
    def can_be_rescheduled(self):
        """Check if appointment can be rescheduled"""
        from django.utils import timezone
        from datetime import datetime
        
        # Combine date and time
        appointment_datetime = datetime.combine(self.appointment_date, self.appointment_time)
        
        # Make it timezone-aware if settings.USE_TZ is True
        if timezone.is_naive(appointment_datetime):
            appointment_datetime = timezone.make_aware(appointment_datetime)
        
        # Compare with current time (both should be aware now)
        return appointment_datetime > timezone.now() and self.status in ['pending', 'confirmed']
