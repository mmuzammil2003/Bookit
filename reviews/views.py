from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Review
from .forms import ReviewForm
from services.models import ServiceProvider


class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/add_review.html'
    
    def form_valid(self, form):
        provider = get_object_or_404(ServiceProvider, pk=self.kwargs['provider_id'])
        
        # Check if user already reviewed this provider
        existing_review = Review.objects.filter(
            customer=self.request.user,
            provider=provider
        ).first()
        
        if existing_review:
            messages.warning(self.request, 'You have already reviewed this provider.')
            return redirect('services:provider_detail', pk=provider.pk)
        
        form.instance.customer = self.request.user
        form.instance.provider = provider
        
        # Link to appointment if provided
        appointment_id = self.request.GET.get('appointment')
        if appointment_id:
            try:
                from appointments.models import Appointment
                appointment = Appointment.objects.get(pk=appointment_id, customer=self.request.user)
                form.instance.appointment = appointment
            except Appointment.DoesNotExist:
                pass
        
        messages.success(self.request, 'Thank you for your review!')
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('services:provider_detail', kwargs={'pk': self.kwargs['provider_id']})
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['provider'] = get_object_or_404(ServiceProvider, pk=self.kwargs['provider_id'])
        return context
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_customer:
            messages.error(request, 'Only customers can leave reviews.')
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

