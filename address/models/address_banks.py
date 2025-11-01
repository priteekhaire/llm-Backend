from django.db import models
import uuid


class AddressBank(models.Model):
    """
    AddressBank model for storing bank information related to addresses
    """
    id = models.AutoField(primary_key=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    address = models.ForeignKey('Address', on_delete=models.CASCADE, null=False, blank=False, related_name='banks')
    bank_name = models.CharField(max_length=255, null=True, blank=True)
    bin = models.CharField(max_length=255, null=True, blank=True)
    bic = models.CharField(max_length=255, null=True, blank=True)
    country = models.ForeignKey('masters.Country', on_delete=models.SET_NULL, null=True, blank=True, related_name='address_banks')
    company = models.ForeignKey('company.Company', on_delete=models.CASCADE, null=False, blank=False, related_name='address_banks')
    created_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='created_address_banks')
    updated_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='updated_address_banks')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'address_banks'
        verbose_name = 'Address Bank'
        verbose_name_plural = 'Address Banks'

    def __str__(self):
        return f"{self.bank_name or 'N/A'} - {self.address}"

