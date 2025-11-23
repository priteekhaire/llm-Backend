from django.urls import path
from .views import register_user, login, superadmin_login, profile, create_user, update_user, list_users, list_roles

urlpatterns = [
    path('register/', register_user, name='register_user'),
    path('login/', login, name='login'),
    path('superadmin/login/', superadmin_login, name='superadmin_login'),
    path('profile/', profile, name='profile'),
    path('create/', create_user, name='create_user'),
    path('roles/', list_roles, name='list_roles'),
    path('', list_users, name='list_users'),
    path('<str:uuid>/update/', update_user, name='update_user'),
]

