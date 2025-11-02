from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import User, CustomerProfile
from .forms import UserRegistrationForm, CustomerProfileForm


class UserRegistrationView(CreateView):
    model = User
    form_class = UserRegistrationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('home')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, f'Welcome! Your account has been created as {form.cleaned_data["role"]}.')
        
        # Create customer profile if role is customer
        if self.object.role == 'customer':
            CustomerProfile.objects.get_or_create(user=self.object)
        
        return response


class UserLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = True
    
    def form_valid(self, form):
        messages.success(self.request, f'Welcome back, {form.get_user().username}!')
        return super().form_valid(form)


def user_logout_view(request):
    """Logout view that redirects to home page"""
    if request.user.is_authenticated:
        messages.success(request, 'You have been logged out successfully.')
    logout(request)
    return redirect('home')
