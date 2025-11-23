from asgiref.sync import sync_to_async
from company.models import Group


class GroupRepository:
    """
    Repository for Group model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getById(id):
        """Get group by ID"""
        try:
            return Group.objects.get(id=id)
        except Group.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get group by UUID with user relationship loaded"""
        try:
            return Group.objects.select_related('user').get(uuid=uuid)
        except Group.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getAll():
        """Get all groups with user relationship loaded"""
        return list(Group.objects.select_related('user').all().order_by('-created_at'))
    
    @staticmethod
    @sync_to_async
    def getCount():
        """Get total count of groups"""
        return Group.objects.count()
    
    @staticmethod
    @sync_to_async
    def getPaginated(page=1, page_size=20, search=None, sort_by=None):
        """
        Get paginated groups with user relationship loaded
        
        Args:
            page: Page number (1-indexed)
            page_size: Number of items per page
            search: Optional search term to filter by group_name (case-insensitive partial match)
            sort_by: Optional sort field and direction in format "field:direction" (e.g., "group_name:asc", "created_at:desc")
                     Allowed fields: group_name, created_at
                     Allowed directions: asc, desc
                     Default: created_at:desc
        
        Returns:
            tuple: (groups_list, total_count)
        """
        offset = (page - 1) * page_size
        queryset = Group.objects.select_related('user').all()
        
        # Apply search filter if provided
        if search:
            queryset = queryset.filter(group_name__icontains=search)
        
        # Apply sorting
        order_by = sort_by if sort_by else '-created_at'  # Default to created_at descending
        queryset = queryset.order_by(order_by)
        
        total_count = queryset.count()
        groups = list(queryset[offset:offset + page_size])
        return groups, total_count
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new group"""
        group = Group.objects.create(**kwargs)
        # Reload with select_related to ensure related objects are available in async context
        return Group.objects.select_related('user').get(pk=group.pk)
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update group by UUID"""
        try:
            group = Group.objects.select_related('user').get(uuid=uuid)
            for key, value in kwargs.items():
                if value is not None:  # Only update non-None values
                    setattr(group, key, value)
            group.save()
            # Reload with select_related to ensure related objects are available in async context
            return Group.objects.select_related('user').get(pk=group.pk)
        except Group.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def delete(id):
        """Delete group by ID"""
        try:
            group = Group.objects.get(id=id)
            group.delete()
            return True
        except Group.DoesNotExist:
            return False

