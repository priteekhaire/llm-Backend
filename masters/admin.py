from django.contrib import admin
from .models import Country, State

# Register your models here.

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']
    readonly_fields = ['uuid', 'created_at']

@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'country', 'created_at']
    list_filter = ['country', 'created_at']
    search_fields = ['name', 'country__name']
    readonly_fields = ['uuid', 'created_at']
