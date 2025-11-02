from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator

User = get_user_model()


class ServiceProvider(models.Model):
    """Service Provider (Doctor/Salon/Organization) Model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='service_provider')
    business_name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)  # e.g., "Salon", "Clinic", "Spa"
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    profile_image = models.ImageField(upload_to='providers/', blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Working Hours - stored as JSON-like format or use TimeField
    monday_start = models.TimeField(blank=True, null=True)
    monday_end = models.TimeField(blank=True, null=True)
    tuesday_start = models.TimeField(blank=True, null=True)
    tuesday_end = models.TimeField(blank=True, null=True)
    wednesday_start = models.TimeField(blank=True, null=True)
    wednesday_end = models.TimeField(blank=True, null=True)
    thursday_start = models.TimeField(blank=True, null=True)
    thursday_end = models.TimeField(blank=True, null=True)
    friday_start = models.TimeField(blank=True, null=True)
    friday_end = models.TimeField(blank=True, null=True)
    saturday_start = models.TimeField(blank=True, null=True)
    saturday_end = models.TimeField(blank=True, null=True)
    sunday_start = models.TimeField(blank=True, null=True)
    sunday_end = models.TimeField(blank=True, null=True)
    
    def __str__(self):
        return self.business_name
    
    @property
    def average_rating(self):
        """Calculate average rating from reviews"""
        reviews = self.reviews.all()
        if reviews.exists():
            return sum(review.rating for review in reviews) / reviews.count()
        return 0
    
    @property
    def total_reviews(self):
        """Get total number of reviews"""
        return self.reviews.count()
    
    def get_working_hours(self, day):
        """Get working hours for a specific day"""
        day_map = {
            'monday': ('monday_start', 'monday_end'),
            'tuesday': ('tuesday_start', 'tuesday_end'),
            'wednesday': ('wednesday_start', 'wednesday_end'),
            'thursday': ('thursday_start', 'thursday_end'),
            'friday': ('friday_start', 'friday_end'),
            'saturday': ('saturday_start', 'saturday_end'),
            'sunday': ('sunday_start', 'sunday_end'),
        }
        
        if day.lower() in day_map:
            start_attr, end_attr = day_map[day.lower()]
            start = getattr(self, start_attr)
            end = getattr(self, end_attr)
            return start, end
        return None, None


class Service(models.Model):
    """Services offered by Service Providers"""
    provider = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in minutes", validators=[MinValueValidator(15)])
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.provider.business_name}"
