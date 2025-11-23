from django.db import models
import uuid


class StorageFile(models.Model):
    """
    StorageFile model - Represents files in storage system
    Files belong to a folder and a company
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    file_name = models.CharField(max_length=255, null=False, blank=False)
    file_size_in_bytes = models.BigIntegerField(null=False, blank=False, default=0)
    folder = models.ForeignKey(
        'StorageFolder',
        on_delete=models.CASCADE,
        related_name='files',
        null=True,
        blank=True
    )
    company = models.ForeignKey(
        'company.Company',
        on_delete=models.CASCADE,
        related_name='storage_files',
        null=True,
        blank=True
    )
    created_by = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='created_storage_files'
    )
    updated_by = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='updated_storage_files'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'storage_files'
        verbose_name = 'Storage File'
        verbose_name_plural = 'Storage Files'
        indexes = [
            models.Index(fields=['company', 'folder']),
            models.Index(fields=['company']),
        ]

    def __str__(self):
        return self.file_name

