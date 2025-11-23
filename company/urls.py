from django.urls import path
from .views import (
    create_company,
    update_company,
    list_companies,
    create_group,
    update_group,
    list_groups
)

urlpatterns = [
    # Company routes (specific routes first)
    path('', list_companies, name='list_companies'),
    path('create/', create_company, name='create_company'),
    
    # Group routes (specific routes before generic patterns)
    path('groups/', list_groups, name='list_groups'),
    path('groups/create/', create_group, name='create_group'),
    path('groups/<str:uuid>/update/', update_group, name='update_group'),
    
    # Generic routes (must come after specific routes)
    path('<str:uuid>/update/', update_company, name='update_company'),
]

