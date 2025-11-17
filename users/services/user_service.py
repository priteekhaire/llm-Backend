from django.db import transaction
from asgiref.sync import sync_to_async
from users.repositories import UserRepository, RoleRepository
from users.models import User
from users.utils import JWTUtils
from company.repositories import CompanyUserRepository


class UserService:
    """
    Service for User business logic with async operations
    """
    
    @staticmethod
    async def get_user_profile(user):
        """
        Get user profile with company and group information
        
        Args:
            user: User instance
            
        Returns:
            dict: User profile data including user, company, group, and role information
        """
        company_user = await CompanyUserRepository.getActiveCompanyUserByUserWithRelations(user)
        if not company_user:
            raise ValueError("No active company found for this user")
        
        return {
            'user': {
                'uuid': str(user.uuid),
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'username': user.username,
                'is_active': user.is_active
            },
            'company': {
                'uuid': str(company_user.company.uuid),
                'company_name': company_user.company.company_name,
                'is_active': company_user.company.is_active
            },
            'group': {
                'uuid': str(company_user.company.group.uuid),
                'group_name': company_user.company.group.group_name,
                'is_active': company_user.company.group.is_active
            },
            'role': {
                'identifier': company_user.role.identifier if company_user.role else None,
                'name': company_user.role.name if company_user.role else None
            }
        }
    
    @staticmethod
    async def register_user(username, email, password, first_name, last_name, role_uuid):
        """
        Register a new user
        """
        # Get role by UUID
        role = await RoleRepository.getByUuid(role_uuid)
        if not role:
            raise ValueError("Role not found")
        
        # Create user
        user_data = {
            'username': username,
            'email': email,
            'password': password,
            'first_name': first_name,
            'last_name': last_name,
            'role': role
        }
        
        user = await UserRepository.create(**user_data)
        return user
    
    @staticmethod
    @sync_to_async
    def register_user_with_company(group_name, company_name, first_name, last_name, email, password):
        """
        Register a new user with group and company creation in a single transaction
        
        Args:
            group_name: Name of the group
            company_name: Name of the company
            first_name: User's first name
            last_name: User's last name
            email: User's email
            password: User's password (will be hashed)
        
        Returns:
            dict: Dictionary containing created user, group, company, and company_user objects
        
        Raises:
            ValueError: If required role is not found
        """
        from users.models import Role
        from company.models import Group, Company, CompanyUser
        
        # Use atomic transaction to ensure all-or-nothing
        with transaction.atomic():
            # Get role by identifier "admin"
            try:
                role = Role.objects.get(identifier='admin')
            except Role.DoesNotExist:
                raise ValueError("Admin role not found. Please ensure the role with identifier 'admin' exists in the database.")
            
            # Generate username from email
            username = email.split('@')[0]
            
            # Create user with hashed password
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                role=role
            )
            
            # Create group
            group = Group.objects.create(
                group_name=group_name,
                user=user
            )
            
            # Create company
            company = Company.objects.create(
                group=group,
                company_name=company_name,
                user=user
            )
            
            # Create company user
            company_user = CompanyUser.objects.create(
                company=company,
                user=user,
                role=role
            )
            
            return {
                'user': user,
                'group': group,
                'company': company,
                'company_user': company_user
            }
    
    @staticmethod
    async def login_user(email, password):
        """
        Authenticate user and generate JWT token with company information
        
        Args:
            email: User's email
            password: User's password
        
        Returns:
            dict: Dictionary containing token, company info, and role
        
        Raises:
            ValueError: If authentication fails
        """
        # Authenticate user using repository
        user = await UserRepository.authenticate(email, password)
        if not user:
            raise ValueError("Invalid email or password")
        
        if not user.is_active:
            raise ValueError("User account is disabled")
        
        # Get user's active company using repository with relations
        company_user = await CompanyUserRepository.getActiveCompanyUserByUserWithRelations(user)
        if not company_user:
            raise ValueError("No active company found for this user")
        
        # Generate JWT token (need to wrap with sync_to_async)
        token = await sync_to_async(JWTUtils.generate_access_token)(user)
        
        return {
            'token': token,
            'company_uuid': str(company_user.company.uuid),
            'company_name': company_user.company.company_name,
            'role_identifier': company_user.role.identifier if company_user.role else None
        }
    
    @staticmethod
    async def login_superadmin(email, password):
        """
        Authenticate superadmin user and generate JWT token
        Superadmin can access everything without requiring company-user relationship
        
        Args:
            email: User's email
            password: User's password
        
        Returns:
            dict: Dictionary containing token and role_identifier
        
        Raises:
            ValueError: If authentication fails or user is not a superadmin
        """
            # Authenticate user using repository with role relationship loaded
        user = await UserRepository.authenticateWithRole(email, password)
        if not user:
            raise ValueError("Invalid email or password")
        
        if not user.is_active:
            raise ValueError("User account is disabled")
        
        # Check if user has superadmin role directly (not through CompanyUser)
        if not user.role:
            raise ValueError("User does not have a role assigned")
        
        # Verify role identifier is "superadmin"
        if user.role.identifier != "superadmin":
            raise ValueError("Access denied. This endpoint is only for superadmin users.")
        
        # Generate JWT token (need to wrap with sync_to_async)
        token = await sync_to_async(JWTUtils.generate_access_token)(user)
        
        return {
            'token': token,
            'role_identifier': user.role.identifier
        }