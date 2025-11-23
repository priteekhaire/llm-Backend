from functools import wraps
from asgiref.sync import sync_to_async
from django.http import HttpRequest
from common.utils import APIResponse
from common.utils.roles import UserRole
from users.utils import JWTUtils
from company.repositories import CompanyUserRepository
from users.repositories import UserRepository



def jwt_auth_required(view_func):
    """
    Decorator to verify JWT token in request headers for async views
    
    The decorator attaches the following attributes to the request:
    - request.user: User instance
    - request.user_id: User's primary key ID
    - request.company_user: CompanyUser instance
    - request.company_id: Company's primary key ID
    - request.group_id: Group's primary key ID
    
    Usage:
        @jwt_auth_required
        async def my_view(request: HttpRequest):
            user_id = request.user_id
            company_id = request.company_id
            group_id = request.group_id
            # Access authenticated user via request.user
            # Access company_user via request.company_user
            pass
    """
    @wraps(view_func)
    async def wrapper(request: HttpRequest, *args, **kwargs):
        try:
            # Get token from Authorization header
            auth_header = request.headers.get('Authorization', '')
            if not auth_header.startswith('Bearer '):
                return APIResponse.error(
                    message="Authentication required. Please provide a valid token.",
                    status_code=401
                )
            
            token = auth_header.split(' ')[1]
            
            # Decode and validate token
            payload = await sync_to_async(JWTUtils.decode_access_token)(token)
            user_id = payload.get('user_id')
            
            # Get user from token (this validates the token)
            user = await JWTUtils.get_user_from_token_async(token)
            if not user:
                return APIResponse.error(
                    message="Invalid or expired token.",
                    status_code=401
                )
            
            # Reload user with role relationship for superadmin check
            user = await UserRepository.getByIdWithRole(user_id)
            if not user:
                return APIResponse.error(
                    message="User not found.",
                    status_code=401
                )
            
            # Check if user is superadmin (has role directly, not through CompanyUser)
            if user.role and user.role.identifier == UserRole.SUPERADMIN:
                # Superadmin users don't require company-user relationship
                request.user = user
                request.user_id = user_id
                request.company_user = None
                request.company_id = None
                request.group_id = None
                request.role_id = user.role.id if user.role else None
                request.role_identifier = user.role.identifier if user.role else None
                return await view_func(request, *args, **kwargs)
            
            # Regular users require company-user relationship
            company_user = await CompanyUserRepository.getActiveCompanyUserByUserWithRelations(user)
            if not company_user:
                return APIResponse.error(
                    message="No active company found for this user.",
                    status_code=401
                )
            
            # Attach user and company information to request
            request.user = user
            request.user_id = user_id
            request.company_user = company_user
            request.company_id = company_user.company.id
            request.group_id = company_user.company.group.id
            request.role_id = company_user.role.id if company_user.role else None
            request.role_identifier = company_user.role.identifier if company_user.role else None
            # Call the original view function
            return await view_func(request, *args, **kwargs)
            
        except Exception as e:
            return APIResponse.error(
                message="Authentication failed.",
                status_code=401,
                exception=e
            )
    
    return wrapper


def role_required(allowed_roles):
    """
    Decorator to check if user has one of the required roles for async views
    Must be used after @jwt_auth_required decorator
    
    Args:
        allowed_roles: List of role identifiers (use UserRole constants)
                      Example: [UserRole.ADMIN, UserRole.SUPERADMIN]
    
    The decorator checks request.role_identifier (set by @jwt_auth_required)
    and returns 403 Forbidden if role doesn't match.
    
    Usage:
        from common.utils.roles import UserRole
        
        @jwt_auth_required
        @role_required([UserRole.ADMIN, UserRole.SUPERADMIN])
        async def my_view(request: HttpRequest):
            # Only users with admin or superadmin role can access
            pass
    """
    def decorator(view_func):
        @wraps(view_func)
        async def wrapper(request: HttpRequest, *args, **kwargs):
            # Check if role_identifier is set (by @jwt_auth_required)
            
            print("role identifier ", request.role_identifier)
            
            if not hasattr(request, 'role_identifier') or not request.role_identifier:
                return APIResponse.error(
                    message="Role information not available. Ensure @jwt_auth_required is applied.",
                    status_code=401
                )
            
            # Check if user's role is in allowed roles
            if request.role_identifier not in allowed_roles:
                return APIResponse.error(
                    message="Access denied. Insufficient permissions.",
                    status_code=403
                )
            
            # User has required role, proceed
            return await view_func(request, *args, **kwargs)
        
        return wrapper
    return decorator


def http_method_required(allowed_methods):
    """
    Decorator to validate HTTP method for async views
    Must be used after @jwt_auth_required decorator
    
    Args:
        allowed_methods: List of allowed HTTP methods (uppercase)
                        Example: ['POST'], ['GET'], ['POST', 'PUT'], ['GET', 'POST']
    
    Usage:
        # POST endpoint
        @jwt_auth_required
        @http_method_required(['POST'])
        async def create_item(request: HttpRequest):
            pass
        
        # GET endpoint
        @jwt_auth_required
        @http_method_required(['GET'])
        async def list_items(request: HttpRequest):
            pass
        
        # Multiple methods allowed
        @jwt_auth_required
        @http_method_required(['PUT', 'PATCH'])
        async def update_item(request: HttpRequest, uuid: str):
            pass
    """
    def decorator(view_func):
        @wraps(view_func)
        async def wrapper(request: HttpRequest, *args, **kwargs):
            # Normalize allowed methods to uppercase
            allowed_methods_upper = [method.upper() for method in allowed_methods]
            
            # Check if request method is allowed
            if request.method not in allowed_methods_upper:
                return APIResponse.error(
                    message=f"Method not allowed. Allowed methods: {', '.join(allowed_methods_upper)}",
                    status_code=405
                )
            
            # Method is valid, proceed
            return await view_func(request, *args, **kwargs)
        
        return wrapper
    return decorator

