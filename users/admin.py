from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Role, User

# Register your models here.

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'identifier', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'identifier']
    readonly_fields = ['uuid', 'created_at']

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_active', 'created_at']
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'uuid', 'created_at', 'updated_at')}),
    )
    readonly_fields = ['uuid', 'created_at']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['username', 'email', 'first_name', 'last_name']
