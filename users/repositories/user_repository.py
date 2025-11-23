from asgiref.sync import sync_to_async
from django.contrib.auth import authenticate as django_authenticate
from django.db.models import Prefetch
from users.models import User
from company.models import CompanyUser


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
        from django.utils import timezone
        try:
            user = User.objects.get(uuid=uuid)
            for key, value in kwargs.items():
                if value is not None:
                    setattr(user, key, value)
            # Always update updated_at timestamp
            user.updated_at = timezone.now()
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
    
    @staticmethod
    @sync_to_async
    def getPaginated(page=1, page_size=20, search=None, sort_by=None, company_uuid=None, group_uuid=None):
        """
        Get paginated users with optional search, sorting, and filters
        
        Args:
            page: Page number (1-indexed)
            page_size: Number of items per page
            search: Optional search term (case-insensitive partial match on first_name, last_name, email, username)
            sort_by: Optional sort field in Django native format (e.g., "first_name", "-created_at")
                     Default: -created_at (newest first)
            company_uuid: Optional filter by company UUID (through CompanyUser relationship)
            group_uuid: Optional filter by group UUID (through CompanyUser -> Company -> Group relationship)
        
        Returns:
            tuple: (users_list, total_count)
        """
        offset = (page - 1) * page_size
        queryset = User.objects.select_related('role').prefetch_related(
            Prefetch(
                'company_users',
                queryset=CompanyUser.objects.select_related('company', 'company__group')
            )
        ).distinct()
        
        # Exclude superadmin users from the list
        queryset = queryset.exclude(role__identifier='superadmin')
        
        # Apply company filter if provided
        if company_uuid:
            queryset = queryset.filter(company_users__company__uuid=company_uuid)
        
        # Apply group filter if provided
        if group_uuid:
            queryset = queryset.filter(company_users__company__group__uuid=group_uuid)
        
        # Apply search filter if provided (search in first_name, last_name, email, username)
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search) |
                Q(username__icontains=search)
            )
        
        # Apply sorting (default to -created_at if not provided)
        order_by = sort_by if sort_by else '-created_at'
        queryset = queryset.order_by(order_by)
        
        total_count = queryset.count()
        users = list(queryset[offset:offset + page_size])
        return users, total_count

