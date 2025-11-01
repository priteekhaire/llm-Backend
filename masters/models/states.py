from django.db import models
import uuid


class State(models.Model):
    """
    State model for master data
    """
    id = models.AutoField(primary_key=True)
    country = models.ForeignKey('Country', on_delete=models.CASCADE, null=False, blank=False)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    name = models.CharField(max_length=255, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'states'
        verbose_name = 'State'
        verbose_name_plural = 'States'

    def __str__(self):
        return self.name

