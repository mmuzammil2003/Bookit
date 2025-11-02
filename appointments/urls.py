from django.urls import path
from .views import (
    AppointmentCreateView, MyAppointmentsListView,
    ProviderAppointmentsListView, update_appointment_status,
    reschedule_appointment
)

app_name = 'appointments'

urlpatterns = [
    path('book/', AppointmentCreateView.as_view(), name='book'),
    path('my-appointments/', MyAppointmentsListView.as_view(), name='my_appointments'),
    path('provider-appointments/', ProviderAppointmentsListView.as_view(), name='provider_appointments'),
    path('<int:pk>/<str:action>/', update_appointment_status, name='update_status'),
    path('<int:pk>/reschedule/', reschedule_appointment, name='reschedule'),
]

