from django import forms
from django.core.exceptions import ValidationError
from .models import Appointment
from services.models import Service, ServiceProvider


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['provider', 'service', 'appointment_date', 'appointment_time', 'notes']
        widgets = {
            'provider': forms.Select(attrs={'class': 'form-control'}),
            'service': forms.Select(attrs={'class': 'form-control'}),
            'appointment_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Any special requests or notes...'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter providers to only active ones
        self.fields['provider'].queryset = ServiceProvider.objects.filter(is_active=True)
        
        # Check if provider is selected in POST data (form submission) or initial data
        provider_id = None
        
        # Check data from args (first positional argument when form is bound)
        if args and args[0]:
            provider_id = args[0].get('provider')
        
        # Also check kwargs['data'] if provided
        if not provider_id and 'data' in kwargs and kwargs['data']:
            provider_id = kwargs['data'].get('provider')
        
        # Check self.data (set after super().__init__)
        if not provider_id and hasattr(self, 'data') and self.data:
            provider_id = self.data.get('provider')
        
        # If no provider in POST data, check initial data
        if not provider_id and self.initial and 'provider' in self.initial:
            provider_id = self.initial.get('provider')
        
        if provider_id:
            try:
                # Handle both string and integer provider_id
                provider_id = int(provider_id) if isinstance(provider_id, str) else provider_id
                provider = ServiceProvider.objects.get(pk=provider_id, is_active=True)
                self.fields['service'].queryset = Service.objects.filter(provider=provider, is_active=True)
            except (ServiceProvider.DoesNotExist, ValueError, TypeError):
                self.fields['service'].queryset = Service.objects.none()
        else:
            # Initially empty, will be populated via JavaScript based on selected provider
            self.fields['service'].queryset = Service.objects.none()
    
    def clean_service(self):
        service = self.cleaned_data.get('service')
        provider = self.cleaned_data.get('provider')
        
        if service and provider:
            # Validate that the service belongs to the selected provider
            if service.provider != provider:
                raise ValidationError('The selected service does not belong to the selected provider.')
            
            # Ensure service is active
            if not service.is_active:
                raise ValidationError('The selected service is not available.')
        
        return service
    
    def clean(self):
        cleaned_data = super().clean()
        provider = cleaned_data.get('provider')
        service = cleaned_data.get('service')
        
        # Update service queryset if provider is selected
        if provider and 'service' in self.errors:
            # If service validation failed, reset the queryset to allow the selected service
            self.fields['service'].queryset = Service.objects.filter(provider=provider, is_active=True)
            # Re-validate service if it was provided
            if service and service.provider == provider:
                try:
                    self.cleaned_data['service'] = service
                    if 'service' in self.errors:
                        del self.errors['service']
                except:
                    pass
        
        return cleaned_data

