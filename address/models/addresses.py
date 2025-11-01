from django.db import models
import uuid


class Address(models.Model):
    """
    Address model for storing person and client addresses
    """
    ADDRESS_TYPE_CHOICES = [
        ('person', 'Person'),
        ('client', 'Client'),
    ]

    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    address_type = models.CharField(max_length=20, choices=ADDRESS_TYPE_CHOICES, null=True, blank=True)
    address_title = models.CharField(max_length=255, null=True, blank=True)
    name = models.CharField(max_length=255, null=True, blank=True)
    forename = models.CharField(max_length=255, null=True, blank=True)
    street_or_number = models.CharField(max_length=255, null=True, blank=True)
    district = models.CharField(max_length=255, null=True, blank=True)
    country = models.ForeignKey('masters.Country', on_delete=models.SET_NULL, null=True, blank=True, related_name='addresses')
    state = models.ForeignKey('masters.State', on_delete=models.SET_NULL, null=True, blank=True, related_name='addresses')
    status = models.CharField(max_length=255, null=True, blank=True)
    processing_indicator_1 = models.CharField(max_length=255, null=True, blank=True)
    processing_indicator_2 = models.CharField(max_length=255, null=True, blank=True)
    processing_indicator_3 = models.CharField(max_length=255, null=True, blank=True)
    processing_indicator_4 = models.CharField(max_length=255, null=True, blank=True)
    telephone_prefix = models.CharField(max_length=50, null=True, blank=True)
    telephone_number = models.CharField(max_length=50, null=True, blank=True)
    fax_prefix = models.CharField(max_length=50, null=True, blank=True)
    fax_number = models.CharField(max_length=50, null=True, blank=True)
    mobile_prefix = models.CharField(max_length=50, null=True, blank=True)
    mobile_number = models.CharField(max_length=50, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    company = models.ForeignKey('company.Company', on_delete=models.CASCADE, null=False, blank=False, related_name='addresses')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='created_addresses')
    updated_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='updated_addresses')

    class Meta:
        db_table = 'addresses'
        verbose_name = 'Address'
        verbose_name_plural = 'Addresses'

    def __str__(self):
        return f"{self.address_title or 'N/A'} - {self.name or 'N/A'}"

