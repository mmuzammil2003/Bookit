from django.urls import path
from .views import ReviewCreateView

app_name = 'reviews'

urlpatterns = [
    path('provider/<int:provider_id>/add/', ReviewCreateView.as_view(), name='add_review'),
]

