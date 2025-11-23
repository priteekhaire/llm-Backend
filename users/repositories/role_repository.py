from asgiref.sync import sync_to_async
from users.models import Role


class RoleRepository:
    """
    Repository for Role model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getById(id):
        """Get role by ID"""
        try:
            return Role.objects.get(id=id)
        except Role.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get role by UUID"""
        try:
            return Role.objects.get(uuid=uuid)
        except Role.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByIdentifier(identifier):
        """Get role by identifier"""
        try:
            return Role.objects.get(identifier=identifier)
        except Role.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new role"""
        return Role.objects.create(**kwargs)
    
    @staticmethod
    @sync_to_async
    def update(id, **kwargs):
        """Update role by ID"""
        try:
            role = Role.objects.get(id=id)
            for key, value in kwargs.items():
                setattr(role, key, value)
            role.save()
            return role
        except Role.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update role by UUID"""
        try:
            role = Role.objects.get(uuid=uuid)
            for key, value in kwargs.items():
                setattr(role, key, value)
            role.save()
            return role
        except Role.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def delete(id):
        """Delete role by ID"""
        try:
            role = Role.objects.get(id=id)
            role.delete()
            return True
        except Role.DoesNotExist:
            return False
    
    @staticmethod
    @sync_to_async
    def deleteByUuid(uuid):
        """Delete role by UUID"""
        try:
            role = Role.objects.get(uuid=uuid)
            role.delete()
            return True
        except Role.DoesNotExist:
            return False
    
    @staticmethod
    @sync_to_async
    def getPaginated(page=1, page_size=20, search=None, sort_by=None):
        """
        Get paginated roles with optional search and sorting
        
        Args:
            page: Page number (1-indexed)
            page_size: Number of items per page
            search: Optional search term (case-insensitive partial match on name, identifier)
            sort_by: Optional sort field in Django native format (e.g., "name", "-created_at")
                     Default: -created_at (newest first)
        
        Returns:
            tuple: (roles_list, total_count)
        """
        offset = (page - 1) * page_size
        queryset = Role.objects.all()
        
        # Exclude superadmin role from the list
        queryset = queryset.exclude(identifier='superadmin')
        
        # Apply search filter if provided (search in name, identifier)
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(identifier__icontains=search)
            )
        
        # Apply sorting (default to -created_at if not provided)
        order_by = sort_by if sort_by else '-created_at'
        queryset = queryset.order_by(order_by)
        
        total_count = queryset.count()
        roles = list(queryset[offset:offset + page_size])
        return roles, total_count

