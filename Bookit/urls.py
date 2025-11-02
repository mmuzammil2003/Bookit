"""
URL configuration for Bookit project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.shortcuts import render

def home(request):
    """Home page view"""
    from services.models import ServiceProvider
    providers = ServiceProvider.objects.filter(is_active=True, is_verified=True)[:6]
    return render(request, 'home.html', {'providers': providers})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('users/', include('users.urls')),
    path('services/', include('services.urls')),
    path('appointments/', include('appointments.urls')),
    path('reviews/', include('reviews.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
