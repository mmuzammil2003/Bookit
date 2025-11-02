from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class Review(models.Model):
    """Reviews and Ratings for Service Providers"""
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='customer_reviews', limit_choices_to={'role': 'customer'})
    provider = models.ForeignKey('services.ServiceProvider', on_delete=models.CASCADE, related_name='reviews')
    appointment = models.ForeignKey('appointments.Appointment', on_delete=models.CASCADE, related_name='appointment_reviews', blank=True, null=True)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['customer', 'provider', 'appointment']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.customer.username} - {self.provider.business_name} - {self.rating} stars"

