from django.urls import path
from .views import get_countries, get_states_by_country_uuid

urlpatterns = [
    path('countries/', get_countries, name='get_countries'),
    path('states/<str:country_uuid>/', get_states_by_country_uuid, name='get_states_by_country_uuid'),
]

