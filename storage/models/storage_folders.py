from django.db import models
import uuid


class StorageFolder(models.Model):
    """
    StorageFolder model - Represents folders in storage system
    Supports hierarchical folder structure with self-referencing parent_folder
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    folder_name = models.CharField(max_length=255, null=False, blank=False)
    parent_folder = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='subfolders',
        null=True,
        blank=True
    )
    company = models.ForeignKey(
        'company.Company',
        on_delete=models.CASCADE,
        related_name='storage_folders',
        null=True,
        blank=True
    )
    created_by = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_storage_folders'
    )
    updated_by = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='updated_storage_folders'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'storage_folders'
        verbose_name = 'Storage Folder'
        verbose_name_plural = 'Storage Folders'
        indexes = [
            models.Index(fields=['company', 'parent_folder']),
            models.Index(fields=['company']),
        ]

    def __str__(self):
        return self.folder_name

