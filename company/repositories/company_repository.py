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
        company = Company.objects.create(**kwargs)
        # Reload with select_related to ensure related objects are available in async context
        return Company.objects.select_related('country', 'state', 'user', 'group').get(pk=company.pk)
    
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
    
    @staticmethod
    @sync_to_async
    def getPaginated(page=1, page_size=20, search=None, sort_by=None):
        """
        Get paginated companies with optional search and sorting
        
        Args:
            page: Page number (1-indexed)
            page_size: Number of items per page
            search: Optional search term (case-insensitive partial match on company_name)
            sort_by: Optional sort field in Django native format (e.g., "company_name", "-company_name")
                     Default: -created_at (newest first)
        
        Returns:
            tuple: (companies_list, total_count)
        """
        offset = (page - 1) * page_size
        queryset = Company.objects.select_related('country', 'state', 'user', 'group').all()
        
        # Apply search filter if provided
        if search:
            queryset = queryset.filter(company_name__icontains=search)
        
        # Apply sorting (default to -created_at if not provided)
        order_by = sort_by if sort_by else '-created_at'
        queryset = queryset.order_by(order_by)
        
        total_count = queryset.count()
        companies = list(queryset[offset:offset + page_size])
        return companies, total_count

