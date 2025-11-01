from django.urls import path
from .views import (
    create_address,
    get_address_detail,
    list_addresses,
    update_address,
    delete_address,
    create_address_bank,
    get_address_bank_detail,
    list_address_banks,
    update_address_bank,
    delete_address_bank
)

urlpatterns = [
    # Address routes
    path('', list_addresses, name='list_addresses'),
    path('create/', create_address, name='create_address'),
    
    # Address Bank routes (must come before generic <str:uuid>/ pattern)
    path('banks/', list_address_banks, name='list_address_banks'),
    path('banks/create/<str:address_uuid>/', create_address_bank, name='create_address_bank'),
    path('banks/<str:uuid>/', get_address_bank_detail, name='get_address_bank_detail'),
    path('banks/<str:uuid>/update/', update_address_bank, name='update_address_bank'),
    path('banks/<str:uuid>/delete/', delete_address_bank, name='delete_address_bank'),
    
    # Address routes with UUID (must come after specific patterns like 'banks/')
    path('<str:uuid>/', get_address_detail, name='get_address_detail'),
    path('<str:uuid>/update/', update_address, name='update_address'),
    path('<str:uuid>/delete/', delete_address, name='delete_address'),
]

