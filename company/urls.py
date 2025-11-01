from django.urls import path
from .views import update_company

urlpatterns = [
    path('<str:uuid>/update/', update_company, name='update_company'),
]

