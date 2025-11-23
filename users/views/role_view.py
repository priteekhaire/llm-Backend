from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, role_required, http_method_required, UserRole
from users.services import RoleService
from users.serializers import RoleDataSerializer, RoleListDataSerializer


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['GET'])
async def list_roles(request: HttpRequest):
    """
    Async view to get paginated list of all roles with optional search and sorting
    Only users with superadmin role can list roles
    
    Query Parameters:
        page: Page number (default: 1)
        page_size: Number of items per page (default: 20, max: 100)
        search: Optional search term (case-insensitive partial match on name, identifier)
        sort: Optional sort parameter in Django native format (e.g., "name", "-name", "created_at", "-created_at")
              Use "-" prefix for descending order
              Allowed values: name, -name, identifier, -identifier, created_at, -created_at
              Default: -created_at
    """
    try:
        # Get pagination, search, and sort parameters from query string
        page = request.GET.get('page', 1)
        page_size = request.GET.get('page_size', 20)
        search = request.GET.get('search', None)
        sort = request.GET.get('sort', None)
        
        # Get paginated roles with search and sorting
        result = await RoleService.get_paginated_roles(page=page, page_size=page_size, search=search, sort=sort)
        
        # Serialize roles using RoleDataSerializer
        roles_serializer = RoleDataSerializer(many=True)
        roles_data = roles_serializer.to_representation(result['roles'])
        
        # Prepare response data with pagination metadata
        response_data = {
            'roles': roles_data,
            'pagination': result['pagination']
        }
        
        # Validate response structure using RoleListDataSerializer
        list_serializer = RoleListDataSerializer(data=response_data)
        if not list_serializer.is_valid():
            # This should not happen, but if structure is invalid, return error
            return APIResponse.error(
                message="Invalid response structure",
                status_code=500
            )
        
        # Use validated data from serializer
        validated_data = list_serializer.validated_data
        
        return APIResponse.success(
            data=validated_data,
            message="Roles retrieved successfully",
            status_code=200
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )

