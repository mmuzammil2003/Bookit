from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from datetime import datetime, timedelta
from django.db.models import Count, Avg, Q
from .models import ServiceProvider, Service
from .forms import ServiceProviderForm, ServiceForm
from reviews.models import Review
from appointments.models import Appointment


class ProviderListView(ListView):
    model = ServiceProvider
    template_name = 'services/provider_list.html'
    context_object_name = 'providers'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = ServiceProvider.objects.filter(is_active=True)
        category = self.request.GET.get('category')
        city = self.request.GET.get('city')
        search = self.request.GET.get('search')
        
        if category:
            queryset = queryset.filter(category__icontains=category)
        if city:
            queryset = queryset.filter(city__icontains=city)
        if search:
            queryset = queryset.filter(
                business_name__icontains=search
            ) | queryset.filter(description__icontains=search)
        
        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ServiceProvider.objects.values_list('category', flat=True).distinct()
        context['cities'] = ServiceProvider.objects.values_list('city', flat=True).distinct()
        return context


class ProviderDetailView(DetailView):
    model = ServiceProvider
    template_name = 'services/provider_detail.html'
    context_object_name = 'provider'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['services'] = self.object.services.filter(is_active=True)
        context['reviews'] = Review.objects.filter(provider=self.object).order_by('-created_at')[:5]
        context['average_rating'] = self.object.average_rating
        context['total_reviews'] = self.object.total_reviews
        return context


class ProviderCreateView(LoginRequiredMixin, CreateView):
    model = ServiceProvider
    form_class = ServiceProviderForm
    template_name = 'services/provider_form.html'
    success_url = reverse_lazy('services:provider_list')
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Service provider profile created successfully!')
        return super().form_valid(form)
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_provider:
            messages.error(request, 'Only service providers can create provider profiles.')
            return redirect('home')
        if ServiceProvider.objects.filter(user=request.user).exists():
            messages.info(request, 'You already have a provider profile.')
            return redirect('services:provider_detail', pk=request.user.service_provider.pk)
        return super().dispatch(request, *args, **kwargs)


class ProviderUpdateView(LoginRequiredMixin, UpdateView):
    model = ServiceProvider
    form_class = ServiceProviderForm
    template_name = 'services/provider_form.html'
    success_url = reverse_lazy('services:provider_list')
    
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.user != request.user:
            messages.error(request, 'You can only edit your own profile.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        messages.success(self.request, 'Profile updated successfully!')
        return super().form_valid(form)


class ServiceCreateView(LoginRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'services/service_form.html'
    
    def form_valid(self, form):
        provider = get_object_or_404(ServiceProvider, user=self.request.user)
        form.instance.provider = provider
        messages.success(self.request, 'Service added successfully!')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('services:provider_detail', kwargs={'pk': self.object.provider.pk})
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_provider or not hasattr(request.user, 'service_provider'):
            messages.error(request, 'You must be a service provider to add services.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)


class ServiceUpdateView(LoginRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'services/service_form.html'
    
    def get_success_url(self):
        return reverse_lazy('services:provider_detail', kwargs={'pk': self.object.provider.pk})
    
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.provider.user != request.user:
            messages.error(request, 'You can only edit your own services.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)


class ProviderDashboardView(LoginRequiredMixin, ListView):
    """Analytics Dashboard for Service Providers"""
    template_name = 'services/provider_dashboard.html'
    context_object_name = 'appointments'
    
    def get_queryset(self):
        if hasattr(self.request.user, 'service_provider'):
            return Appointment.objects.filter(
                provider=self.request.user.service_provider
            ).order_by('-appointment_date', '-appointment_time')
        return Appointment.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        if not hasattr(self.request.user, 'service_provider'):
            return context
        
        provider = self.request.user.service_provider
        now = timezone.now()
        today = now.date()
        this_week_start = today - timedelta(days=today.weekday())
        this_month_start = today.replace(day=1)
        
        # Appointments statistics
        all_appointments = Appointment.objects.filter(provider=provider)
        context['total_appointments'] = all_appointments.count()
        context['pending_appointments'] = all_appointments.filter(status='pending').count()
        context['confirmed_appointments'] = all_appointments.filter(status='confirmed').count()
        context['completed_appointments'] = all_appointments.filter(status='completed').count()
        context['cancelled_appointments'] = all_appointments.filter(status='cancelled').count()
        
        # Today's appointments
        context['today_appointments'] = all_appointments.filter(
            appointment_date=today
        ).count()
        
        # This week's appointments
        context['week_appointments'] = all_appointments.filter(
            appointment_date__gte=this_week_start
        ).count()
        
        # This month's appointments
        context['month_appointments'] = all_appointments.filter(
            appointment_date__gte=this_month_start
        ).count()
        
        # Upcoming appointments (next 7 days)
        context['upcoming_appointments'] = all_appointments.filter(
            appointment_date__gte=today,
            appointment_date__lte=today + timedelta(days=7),
            status__in=['pending', 'confirmed']
        ).order_by('appointment_date', 'appointment_time')[:10]
        
        # Reviews statistics
        reviews = Review.objects.filter(provider=provider)
        context['total_reviews'] = reviews.count()
        context['average_rating'] = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
        context['rating_breakdown'] = {
            5: reviews.filter(rating=5).count(),
            4: reviews.filter(rating=4).count(),
            3: reviews.filter(rating=3).count(),
            2: reviews.filter(rating=2).count(),
            1: reviews.filter(rating=1).count(),
        }
        
        # Recent reviews
        context['recent_reviews'] = reviews.order_by('-created_at')[:5]
        
        # Services statistics
        context['total_services'] = provider.services.count()
        context['active_services'] = provider.services.filter(is_active=True).count()
        
        # Revenue estimate (if appointments had prices)
        completed_with_prices = all_appointments.filter(
            status='completed'
        ).select_related('service')
        # This is an estimate - in a real system, you'd track actual payments
        context['revenue_estimate'] = sum(
            appt.service.price if appt.service else 0 
            for appt in completed_with_prices
        )
        
        # Appointment status distribution
        context['status_distribution'] = {
            'Pending': all_appointments.filter(status='pending').count(),
            'Confirmed': all_appointments.filter(status='confirmed').count(),
            'Completed': all_appointments.filter(status='completed').count(),
            'Cancelled': all_appointments.filter(status='cancelled').count(),
            'Rejected': all_appointments.filter(status='rejected').count(),
        }
        
        return context
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_provider or not hasattr(request.user, 'service_provider'):
            messages.error(request, 'Only service providers can access the dashboard.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)


def get_provider_services(request, provider_id):
    """API endpoint to get services for a provider"""
    provider = get_object_or_404(ServiceProvider, pk=provider_id)
    services = Service.objects.filter(provider=provider, is_active=True)
    services_data = [
        {
            'id': service.id,
            'name': service.name,
            'description': service.description,
            'duration': service.duration,
            'price': str(service.price),
        }
        for service in services
    ]
    return JsonResponse({'services': services_data})
