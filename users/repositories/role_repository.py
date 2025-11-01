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

