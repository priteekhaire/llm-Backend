from django.db import models
import uuid


class StorageShare(models.Model):
    """
    StorageShare model - Represents sharing of files and folders
    Can share with either a user or a company (or both)
    Either file or folder must be specified (not both)
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    shared_by = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='shared_resources',
        null=False,
        blank=False
    )
    share_with_user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        related_name='shared_with_me',
        null=True,
        blank=True
    )
    share_with_company = models.ForeignKey(
        'company.Company',
        on_delete=models.CASCADE,
        related_name='shared_resources',
        null=True,
        blank=True
    )
    file = models.ForeignKey(
        'StorageFile',
        on_delete=models.CASCADE,
        related_name='shares',
        null=True,
        blank=True
    )
    folder = models.ForeignKey(
        'StorageFolder',
        on_delete=models.CASCADE,
        related_name='shares',
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'storage_share'
        verbose_name = 'Storage Share'
        verbose_name_plural = 'Storage Shares'
        indexes = [
            models.Index(fields=['shared_by']),
            models.Index(fields=['share_with_user']),
            models.Index(fields=['share_with_company']),
            models.Index(fields=['file']),
            models.Index(fields=['folder']),
        ]
        constraints = [
            # Ensure exactly one of file or folder is set (mutual exclusivity)
            models.CheckConstraint(
                check=(models.Q(file__isnull=False) & models.Q(folder__isnull=True)) |
                      (models.Q(file__isnull=True) & models.Q(folder__isnull=False)),
                name='storage_share_must_have_exactly_one_resource'
            ),
            # Ensure at least one of share_with_user or share_with_company is set
            models.CheckConstraint(
                check=models.Q(share_with_user__isnull=False) | models.Q(share_with_company__isnull=False),
                name='storage_share_must_have_share_with'
            ),
        ]

    def __str__(self):
        resource = self.file.file_name if self.file else self.folder.folder_name
        share_with = self.share_with_user.username if self.share_with_user else self.share_with_company.company_name
        return f"{resource} shared with {share_with} by {self.shared_by.username}"

