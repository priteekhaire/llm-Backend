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
        """Get group by UUID"""
        try:
            return Group.objects.get(uuid=uuid)
        except Group.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new group"""
        return Group.objects.create(**kwargs)
    
    @staticmethod
    @sync_to_async
    def update(id, **kwargs):
        """Update group by ID"""
        try:
            group = Group.objects.get(id=id)
            for key, value in kwargs.items():
                setattr(group, key, value)
            group.save()
            return group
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

