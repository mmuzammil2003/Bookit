from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('customer', 'provider', 'rating', 'created_at')
    list_filter = ('rating', 'created_at', 'provider')
    search_fields = ('customer__username', 'provider__business_name', 'comment')
    readonly_fields = ('created_at', 'updated_at')

