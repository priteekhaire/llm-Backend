from django.db import models
import uuid


class Group(models.Model):
    """
    Group model - A group contains multiple companies
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    group_name = models.CharField(max_length=255, null=False, blank=False)
    is_active = models.BooleanField(default=True)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='groups_owned', null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'groups'
        verbose_name = 'Group'
        verbose_name_plural = 'Groups'

    def __str__(self):
        return self.group_name
