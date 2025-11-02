from django import forms
from .models import ServiceProvider, Service


class ServiceProviderForm(forms.ModelForm):
    class Meta:
        model = ServiceProvider
        fields = [
            'business_name', 'description', 'category', 'address', 
            'city', 'state', 'zip_code', 'phone', 'email', 'profile_image',
            'monday_start', 'monday_end', 'tuesday_start', 'tuesday_end',
            'wednesday_start', 'wednesday_end', 'thursday_start', 'thursday_end',
            'friday_start', 'friday_end', 'saturday_start', 'saturday_end',
            'sunday_start', 'sunday_end'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'business_name': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'zip_code': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'monday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'monday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'tuesday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'tuesday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'wednesday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'wednesday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'thursday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'thursday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'friday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'friday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'saturday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'saturday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'sunday_start': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'sunday_end': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description', 'duration', 'price', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'min': 15}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

