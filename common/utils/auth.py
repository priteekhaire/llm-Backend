from functools import wraps
from asgiref.sync import sync_to_async
from django.http import HttpRequest
from common.utils import APIResponse
from users.utils import JWTUtils
from company.repositories import CompanyUserRepository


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
            
            # Get user from token
            user = await JWTUtils.get_user_from_token_async(token)
            if not user:
                return APIResponse.error(
                    message="Invalid or expired token.",
                    status_code=401
                )
            
            # Get user's active company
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
            request.role_id = company_user.role.id
            request.role_identifier = company_user.role.identifier
            # Call the original view function
            return await view_func(request, *args, **kwargs)
            
        except Exception as e:
            return APIResponse.error(
                message="Authentication failed.",
                status_code=401,
                exception=e
            )
    
    return wrapper

