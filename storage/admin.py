from django.contrib import admin
from .models import StorageFolder, StorageFile, StorageShare


@admin.register(StorageFolder)
class StorageFolderAdmin(admin.ModelAdmin):
    list_display = ('id', 'folder_name', 'company', 'parent_folder', 'created_by', 'created_at')
    list_filter = ('company', 'created_at')
    search_fields = ('folder_name',)
    raw_id_fields = ('parent_folder', 'company', 'created_by', 'updated_by')


@admin.register(StorageFile)
class StorageFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'file_name', 'file_size_in_bytes', 'folder', 'company', 'created_by', 'created_at')
    list_filter = ('company', 'folder', 'created_at')
    search_fields = ('file_name',)
    raw_id_fields = ('folder', 'company', 'created_by', 'updated_by')


@admin.register(StorageShare)
class StorageShareAdmin(admin.ModelAdmin):
    list_display = ('id', 'shared_by', 'share_with_user', 'share_with_company', 'file', 'folder', 'created_at')
    list_filter = ('share_with_company', 'created_at')
    search_fields = ('shared_by__username', 'share_with_user__username')
    raw_id_fields = ('shared_by', 'share_with_user', 'share_with_company', 'file', 'folder')
