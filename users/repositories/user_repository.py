from asgiref.sync import sync_to_async
from django.contrib.auth import authenticate as django_authenticate
from users.models import User


class UserRepository:
    """
    Repository for User model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getById(id):
        """Get user by ID"""
        try:
            return User.objects.get(id=id)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get user by UUID"""
        try:
            return User.objects.get(uuid=uuid)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByEmail(email):
        """Get user by email"""
        try:
            return User.objects.get(email=email)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def emailExists(email):
        """Check if email exists"""
        return User.objects.filter(email=email).exists()
    
    @staticmethod
    @sync_to_async
    def authenticate(email, password):
        """Authenticate user by email and password"""
        # Get user by email first
        try:
            user_obj = User.objects.get(email=email)
            # Then authenticate with username and password
            user = django_authenticate(username=user_obj.username, password=password)
            return user
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getByIdWithRole(id):
        """Get user by ID with role relationship loaded"""
        try:
            return User.objects.select_related('role').get(id=id)
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def authenticateWithRole(email, password):
        """Authenticate user by email and password, returning user with role relationship loaded"""
        # Get user by email first
        try:
            user_obj = User.objects.get(email=email)
            # Then authenticate with username and password
            user = django_authenticate(username=user_obj.username, password=password)
            if user:
                # Refetch user with role relationship to avoid async issues
                return User.objects.select_related('role').get(id=user.id)
            return None
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new user"""
        return User.objects.create(**kwargs)
    
    @staticmethod
    @sync_to_async
    def create_with_password(username, email, password, first_name=None, last_name=None, **extra_fields):
        """
        Create a new user with hashed password
        """
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            **extra_fields
        )
        return user
    
    @staticmethod
    @sync_to_async
    def update(id, **kwargs):
        """Update user by ID"""
        try:
            user = User.objects.get(id=id)
            for key, value in kwargs.items():
                setattr(user, key, value)
            user.save()
            return user
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def updateByUuid(uuid, **kwargs):
        """Update user by UUID"""
        try:
            user = User.objects.get(uuid=uuid)
            for key, value in kwargs.items():
                setattr(user, key, value)
            user.save()
            return user
        except User.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def delete(id):
        """Delete user by ID"""
        try:
            user = User.objects.get(id=id)
            user.delete()
            return True
        except User.DoesNotExist:
            return False
    
    @staticmethod
    @sync_to_async
    def deleteByUuid(uuid):
        """Delete user by UUID"""
        try:
            user = User.objects.get(uuid=uuid)
            user.delete()
            return True
        except User.DoesNotExist:
            return False

