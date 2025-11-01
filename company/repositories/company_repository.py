from asgiref.sync import sync_to_async
from company.models import Company
from django.utils import timezone


class CompanyRepository:
    """
    Repository for Company model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getById(id):
        """Get company by ID"""
        try:
            return Company.objects.get(id=id)
        except Company.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get company by UUID"""
        try:
            return Company.objects.select_related('country', 'state', 'user', 'group').get(uuid=uuid)
        except Company.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new company"""
        return Company.objects.create(**kwargs)
    
    @staticmethod
    @sync_to_async
    def update(id, **kwargs):
        """Update company by ID"""
        try:
            company = Company.objects.get(id=id)
            for key, value in kwargs.items():
                setattr(company, key, value)
            company.save()
            return company
        except Company.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update company by UUID"""
        try:
            # Use select_related to prefetch related objects
            company = Company.objects.select_related('country', 'state', 'user', 'group').get(uuid=uuid)
            for key, value in kwargs.items():
                if value is not None:  # Only update non-None values
                    setattr(company, key, value)
            # Always update updated_at timestamp
            company.updated_at = timezone.now()
            company.save()
            # Reload with select_related to ensure related objects are available in async context
            company = Company.objects.select_related('country', 'state', 'user', 'group').get(pk=company.pk)
            return company
        except Company.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def delete(id):
        """Delete company by ID"""
        try:
            company = Company.objects.get(id=id)
            company.delete()
            return True
        except Company.DoesNotExist:
            return False

