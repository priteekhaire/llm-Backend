from django.db import transaction
from asgiref.sync import sync_to_async
from users.repositories import UserRepository, RoleRepository
from users.models import User, Role
from users.utils import JWTUtils
from company.repositories import CompanyUserRepository
from company.models import Company, CompanyUser, Group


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
    
    @staticmethod
    @sync_to_async
    def create_user_with_company(first_name, last_name, email, company_uuid, role_uuid=None, default_password='DefaultPassword123!'):
        """
        Create a new user and associate with an existing company
        This method is used by superadmin to create users
        
        Args:
            first_name: User's first name
            last_name: User's last name (optional)
            email: User's email
            company_uuid: UUID of the company to associate user with
            role_uuid: Optional UUID of the role (defaults to 'admin' role if not provided)
            default_password: Default password for the user (default: 'DefaultPassword123!')
        
        Returns:
            dict: Dictionary containing created user and company_user objects
        
        Raises:
            ValueError: If company not found, email already exists, or role not found
        """
        # Use atomic transaction to ensure all-or-nothing
        with transaction.atomic():
            # Get company by UUID
            try:
                company = Company.objects.select_related('group', 'user').get(uuid=company_uuid)
            except Company.DoesNotExist:
                raise ValueError(f"Company with UUID {company_uuid} not found")
            
            # Check if email already exists
            if User.objects.filter(email=email).exists():
                raise ValueError("A user with this email already exists")
            
            # Get role - use provided role_uuid or default to 'admin' role
            if role_uuid:
                try:
                    role = Role.objects.get(uuid=role_uuid)
                except Role.DoesNotExist:
                    raise ValueError(f"Role with UUID {role_uuid} not found")
            else:
                # Default to 'admin' role
                try:
                    role = Role.objects.get(identifier='admin')
                except Role.DoesNotExist:
                    raise ValueError("Admin role not found. Please ensure the role with identifier 'admin' exists in the database.")
            
            # Generate username from email
            username = email.split('@')[0]
            # Ensure username is unique
            base_username = username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}{counter}"
                counter += 1
            
            # Create user with default password
            user = User.objects.create_user(
                username=username,
                email=email,
                password=default_password,
                first_name=first_name,
                last_name=last_name or '',
                role=role
            )
            
            # Create company user relationship
            company_user = CompanyUser.objects.create(
                company=company,
                user=user,
                role=role
            )
            
            return {
                'user': user,
                'company_user': company_user
            }
    
    @staticmethod
    async def update_user_by_uuid(user_uuid, data):
        """
        Update user by UUID
        This method is used by superadmin to update users
        
        Args:
            user_uuid: UUID of the user to update
            data: Dictionary containing fields to update (first_name, last_name, email, is_active, role_uuid)
        
        Returns:
            User: Updated user instance
        
        Raises:
            ValueError: If user not found, email already exists for another user, or role not found
        """
        # Get user by UUID
        user = await UserRepository.getByUuid(user_uuid)
        if not user:
            raise ValueError(f"User with UUID {user_uuid} not found")
        
        # Check if email is being updated and validate uniqueness
        if 'email' in data and data['email']:
            new_email = data['email']
            # Only validate if email is different from current email
            if new_email != user.email:
                # Check if email exists for another user
                existing_user = await UserRepository.getByEmail(new_email)
                if existing_user and str(existing_user.uuid) != str(user_uuid):
                    raise ValueError("A user with this email already exists")
        
        # Handle role update if role_uuid is provided
        update_data = {}
        if 'role_uuid' in data:
            if data['role_uuid']:
                role = await RoleRepository.getByUuid(data['role_uuid'])
                if not role:
                    raise ValueError(f"Role with UUID {data['role_uuid']} not found")
                update_data['role'] = role
            else:
                update_data['role'] = None
        
        # Map other fields
        field_mapping = {
            'first_name': 'first_name',
            'last_name': 'last_name',
            'email': 'email',
            'is_active': 'is_active',
        }
        for key, field_name in field_mapping.items():
            if key in data:
                update_data[field_name] = data[key]
        
        # Update user
        updated_user = await UserRepository.updateByUuid(user_uuid, **update_data)
        if not updated_user:
            raise ValueError("Failed to update user")
        
        return updated_user
    
    @staticmethod
    async def get_paginated_users(page=1, page_size=20, search=None, sort=None, company_uuid=None, group_uuid=None):
        """
        Get paginated users with optional search, sorting, and filters
        
        Args:
            page: Page number (1-indexed, default: 1)
            page_size: Number of items per page (default: 20, max: 100)
            search: Optional search term (case-insensitive partial match on first_name, last_name, email, username)
            sort: Optional sort parameter in Django native format (e.g., "first_name", "-first_name", "created_at", "-created_at")
                  Use "-" prefix for descending order
                  Default: -created_at
            company_uuid: Optional filter by company UUID (through CompanyUser relationship)
            group_uuid: Optional filter by group UUID (through CompanyUser -> Company -> Group relationship)
        
        Returns:
            dict: {
                'users': list of users,
                'pagination': {
                    'page': current page,
                    'page_size': items per page,
                    'total_count': total number of users (after filters),
                    'total_pages': total number of pages,
                    'has_next': boolean,
                    'has_previous': boolean
                }
            }
        """
        # Validate page and page_size
        page = max(1, int(page)) if page else 1
        page_size = max(1, min(100, int(page_size))) if page_size else 20  # Limit to 100 per page
        
        # Clean search term (strip whitespace, None if empty)
        search_term = search.strip() if search and isinstance(search, str) else None
        search_term = search_term if search_term else None
        
        # Validate sort parameter (Django native format: "field" or "-field")
        sort_by = None
        if sort:
            sort = sort.strip()
            # Define allowed sort values for users
            allowed_sorts = ['first_name', '-first_name', 'last_name', '-last_name', 'email', '-email', 'username', '-username', 'created_at', '-created_at']
            if sort not in allowed_sorts:
                raise ValueError(f"Invalid sort parameter. Allowed values: {', '.join(allowed_sorts)}")
            sort_by = sort
        else:
            # Default sort: created_at descending
            sort_by = '-created_at'
        
        # Clean UUID filters (strip whitespace, None if empty)
        company_filter = company_uuid.strip() if company_uuid and isinstance(company_uuid, str) else None
        company_filter = company_filter if company_filter else None
        group_filter = group_uuid.strip() if group_uuid and isinstance(group_uuid, str) else None
        group_filter = group_filter if group_filter else None
        
        users, total_count = await UserRepository.getPaginated(
            page=page,
            page_size=page_size,
            search=search_term,
            sort_by=sort_by,
            company_uuid=company_filter,
            group_uuid=group_filter
        )
        
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 0
        
        return {
            'users': users,
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': total_count,
                'total_pages': total_pages,
                'has_next': page < total_pages,
                'has_previous': page > 1
            }
        }