from asgiref.sync import sync_to_async
from address.models import Address
from django.utils import timezone


class AddressRepository:
    """
    Repository for Address model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get address by UUID"""
        try:
            return Address.objects.select_related('country', 'state').get(uuid=uuid)
        except Address.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getAll(company_id):
        """Get all addresses for a company"""
        return list(
            Address.objects
            .select_related('country', 'state')
            .prefetch_related('banks')
            .filter(company__id=company_id)
            .order_by('-created_at')
        )
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new address"""
        address = Address.objects.create(**kwargs)
        # Reload with select_related to ensure related objects are available in async context
        return Address.objects.select_related('country', 'state').get(pk=address.pk)
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update address by UUID"""
        try:
            # Use select_related to prefetch related objects
            address = Address.objects.select_related('country', 'state').get(uuid=uuid)
            for key, value in kwargs.items():
                if value is not None:  # Only update non-None values
                    setattr(address, key, value)
            # Always update updated_at timestamp
            address.updated_at = timezone.now()
            address.save()
            # Reload with select_related to ensure related objects are available in async context
            address = Address.objects.select_related('country', 'state').get(pk=address.pk)
            return address
        except Address.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def deleteByUuid(uuid):
        """Delete address by UUID"""
        try:
            address = Address.objects.get(uuid=uuid)
            address.delete()
            return True
        except Address.DoesNotExist:
            return False

