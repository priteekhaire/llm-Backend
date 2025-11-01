from django.db import models
import uuid


class Company(models.Model):
    """
    Company model - Belongs to a group and contains multiple company users
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    group = models.ForeignKey('Group', on_delete=models.CASCADE, related_name='companies', null=False, blank=False)
    company_name = models.CharField(max_length=255, null=False, blank=False)
    address_line_1 = models.CharField(max_length=255, null=True, blank=True)
    address_line_2 = models.CharField(max_length=255, null=True, blank=True)
    user = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True)
    country = models.ForeignKey('masters.Country', on_delete=models.SET_NULL, null=True, blank=True)
    state = models.ForeignKey('masters.State', on_delete=models.SET_NULL, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'companies'
        verbose_name = 'Company'
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.company_name
