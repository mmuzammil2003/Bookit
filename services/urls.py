from django.urls import path
from .views import (
    ProviderListView, ProviderDetailView, 
    ProviderCreateView, ProviderUpdateView,
    ServiceCreateView, ServiceUpdateView,
    ProviderDashboardView, get_provider_services
)

app_name = 'services'

urlpatterns = [
    path('', ProviderListView.as_view(), name='provider_list'),
    path('<int:pk>/', ProviderDetailView.as_view(), name='provider_detail'),
    path('<int:provider_id>/services/', get_provider_services, name='provider_services'),
    path('create/', ProviderCreateView.as_view(), name='provider_create'),
    path('<int:pk>/update/', ProviderUpdateView.as_view(), name='provider_update'),
    path('dashboard/', ProviderDashboardView.as_view(), name='provider_dashboard'),
    path('services/create/', ServiceCreateView.as_view(), name='service_create'),
    path('services/<int:pk>/update/', ServiceUpdateView.as_view(), name='service_update'),
]

