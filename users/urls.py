from django.urls import path
from .views import register_user, login, profile

urlpatterns = [
    path('register/', register_user, name='register_user'),
    path('login/', login, name='login'),
    path('profile/', profile, name='profile'),
]

