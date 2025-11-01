from asgiref.sync import sync_to_async
from address.models import AddressBank
from django.utils import timezone


class AddressBankRepository:
    """
    Repository for AddressBank model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get address bank by UUID"""
        try:
            return AddressBank.objects.select_related('address', 'country').get(uuid=uuid)
        except AddressBank.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getAll(company_id):
        """Get all address banks for a company"""
        return list(
            AddressBank.objects
            .select_related('address', 'country')
            .filter(company__id=company_id)
            .order_by('-created_at')
        )
    
    @staticmethod
    @sync_to_async
    def getByAddressUuid(address_uuid, company_id):
        """Get all address banks for a specific address"""
        return list(
            AddressBank.objects
            .select_related('address', 'country')
            .filter(address__uuid=address_uuid, company__id=company_id)
            .order_by('-created_at')
        )
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new address bank"""
        address_bank = AddressBank.objects.create(**kwargs)
        # Reload with select_related to ensure related objects are available in async context
        return AddressBank.objects.select_related('address', 'country').get(pk=address_bank.pk)
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update address bank by UUID"""
        try:
            # Use select_related to prefetch related objects
            address_bank = AddressBank.objects.select_related('address', 'country').get(uuid=uuid)
            for key, value in kwargs.items():
                if value is not None:  # Only update non-None values
                    setattr(address_bank, key, value)
            # Always update updated_at timestamp
            address_bank.updated_at = timezone.now()
            address_bank.save()
            # Reload with select_related to ensure related objects are available in async context
            address_bank = AddressBank.objects.select_related('address', 'country').get(pk=address_bank.pk)
            return address_bank
        except AddressBank.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def deleteByUuid(uuid):
        """Delete address bank by UUID"""
        try:
            address_bank = AddressBank.objects.get(uuid=uuid)
            address_bank.delete()
            return True
        except AddressBank.DoesNotExist:
            return False

