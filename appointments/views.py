from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from datetime import datetime
from .models import Appointment
from .forms import AppointmentForm
from services.models import Service


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/book_appointment.html'
    
    def form_valid(self, form):
        form.instance.customer = self.request.user
        form.instance.status = 'pending'
        
        # Check if time slot is available
        existing = Appointment.objects.filter(
            provider=form.cleaned_data['provider'],
            appointment_date=form.cleaned_data['appointment_date'],
            appointment_time=form.cleaned_data['appointment_time'],
            status__in=['pending', 'confirmed']
        ).exists()
        
        if existing:
            messages.error(self.request, 'This time slot is already booked. Please choose another time.')
            return self.form_invalid(form)
        
        messages.success(self.request, 'Appointment booked successfully! Waiting for provider confirmation.')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('appointments:my_appointments')
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_customer:
            messages.error(request, 'Only customers can book appointments.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)
    
    def get_form(self, form_class=None):
        """Override to ensure form gets POST data correctly"""
        form = super().get_form(form_class)
        # If this is a POST request with errors, ensure service queryset is populated
        if self.request.method == 'POST' and form.errors and 'provider' in self.request.POST:
            provider_id = self.request.POST.get('provider')
            if provider_id:
                try:
                    from services.models import ServiceProvider, Service
                    provider = ServiceProvider.objects.get(pk=int(provider_id), is_active=True)
                    form.fields['service'].queryset = Service.objects.filter(provider=provider, is_active=True)
                except (ServiceProvider.DoesNotExist, ValueError):
                    pass
        return form


class MyAppointmentsListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/my_appointments.html'
    context_object_name = 'appointments'
    
    def get_queryset(self):
        if self.request.user.is_customer:
            return Appointment.objects.filter(customer=self.request.user).order_by('-appointment_date', '-appointment_time')
        elif self.request.user.is_provider:
            return Appointment.objects.filter(provider=self.request.user.service_provider).order_by('-appointment_date', '-appointment_time')
        return Appointment.objects.none()


class ProviderAppointmentsListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/provider_appointments.html'
    context_object_name = 'appointments'
    
    def get_queryset(self):
        if hasattr(self.request.user, 'service_provider'):
            return Appointment.objects.filter(
                provider=self.request.user.service_provider
            ).order_by('-appointment_date', '-appointment_time')
        return Appointment.objects.none()
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_provider or not hasattr(request.user, 'service_provider'):
            messages.error(request, 'Only service providers can access this page.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)


def update_appointment_status(request, pk, action):
    """Update appointment status (confirm/reject/cancel)"""
    appointment = get_object_or_404(Appointment, pk=pk)
    
    if action == 'confirm':
        if request.user.is_provider and appointment.provider.user == request.user:
            appointment.status = 'confirmed'
            messages.success(request, 'Appointment confirmed!')
        else:
            messages.error(request, 'You can only confirm your own appointments.')
    elif action == 'reject':
        if request.user.is_provider and appointment.provider.user == request.user:
            appointment.status = 'rejected'
            messages.success(request, 'Appointment rejected.')
        else:
            messages.error(request, 'You can only reject your own appointments.')
    elif action == 'cancel':
        if appointment.customer == request.user or (request.user.is_provider and appointment.provider.user == request.user):
            if appointment.can_be_cancelled():
                appointment.status = 'cancelled'
                messages.success(request, 'Appointment cancelled.')
            else:
                messages.error(request, 'Appointments can only be cancelled 24 hours in advance.')
        else:
            messages.error(request, 'You cannot cancel this appointment.')
    elif action == 'complete':
        if request.user.is_provider and appointment.provider.user == request.user:
            appointment.status = 'completed'
            messages.success(request, 'Appointment marked as completed!')
        else:
            messages.error(request, 'Only the service provider can mark appointments as completed.')
    else:
        messages.error(request, 'Invalid action.')
        return redirect('appointments:my_appointments')
    
    appointment.save()
    
    if request.user.is_provider:
        return redirect('appointments:provider_appointments')
    return redirect('appointments:my_appointments')


def reschedule_appointment(request, pk):
    """Reschedule an appointment"""
    appointment = get_object_or_404(Appointment, pk=pk, customer=request.user)
    
    if request.method == 'POST':
        new_date = request.POST.get('appointment_date')
        new_time = request.POST.get('appointment_time')
        
        if not appointment.can_be_rescheduled():
            messages.error(request, 'This appointment cannot be rescheduled.')
            return redirect('appointments:my_appointments')
        
        # Check if new time slot is available
        existing = Appointment.objects.filter(
            provider=appointment.provider,
            appointment_date=new_date,
            appointment_time=new_time,
            status__in=['pending', 'confirmed']
        ).exclude(pk=pk).exists()
        
        if existing:
            messages.error(request, 'This time slot is already booked.')
        else:
            appointment.appointment_date = new_date
            appointment.appointment_time = new_time
            appointment.status = 'pending'  # Reset to pending for provider confirmation
            appointment.save()
            messages.success(request, 'Appointment rescheduled! Waiting for provider confirmation.')
        
        return redirect('appointments:my_appointments')
    
    return render(request, 'appointments/reschedule.html', {'appointment': appointment})
