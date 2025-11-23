import json
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, role_required, http_method_required, UserRole
from company.services import GroupService
from company.serializers import (
    GroupCreateSerializer,
    GroupUpdateSerializer,
    GroupDataSerializer,
    GroupListDataSerializer
)


def serialize_group(group):
    """Helper function to serialize group object using GroupDataSerializer"""
    serializer = GroupDataSerializer()
    return serializer.to_representation(group)


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['POST'])
async def create_group(request: HttpRequest):
    """
    Async view to create a new group
    Only users with superadmin role can create groups
    """
    try:
        # Get user_id from auth
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = GroupCreateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Create group (role check handled by @role_required decorator)
        group = await GroupService.create_group(
            serializer.validated_data,
            user_id
        )
        
        # Serialize group
        group_data = serialize_group(group)
        
        return APIResponse.success(
            data=group_data,
            message="Group created successfully",
            status_code=201
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError as e:
        return APIResponse.error(
            message=f"Invalid JSON in request body: {str(e)}",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['PUT', 'PATCH'])
async def update_group(request: HttpRequest, uuid: str):
    """
    Async view to update group details by UUID
    Only users with superadmin role can update groups
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = GroupUpdateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Update group (role check handled by @role_required decorator)
        group = await GroupService.update_group_by_uuid(
            uuid,
            serializer.validated_data
        )
        
        if not group:
            return APIResponse.error(
                message="Group not found",
                status_code=404
            )
        
        # Serialize group
        group_data = serialize_group(group)
        
        return APIResponse.success(
            data=group_data,
            message="Group updated successfully",
            status_code=200
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError as e:
        return APIResponse.error(
            message=f"Invalid JSON in request body: {str(e)}",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['GET'])
async def list_groups(request: HttpRequest):
    """
    Async view to get paginated list of all groups with optional search and sorting
    Only users with superadmin role can list groups
    
    Query Parameters:
        page: Page number (default: 1)
        page_size: Number of items per page (default: 20, max: 100)
        search: Optional search term to filter by group_name (case-insensitive partial match)
        sort: Optional sort parameter in Django native format (e.g., "group_name", "-group_name", "created_at", "-created_at")
              Use "-" prefix for descending order
              Allowed values: group_name, -group_name, created_at, -created_at
              Default: -created_at
    """
    try:
        # Get pagination, search, and sort parameters from query string
        page = request.GET.get('page', 1)
        page_size = request.GET.get('page_size', 20)
        search = request.GET.get('search', None)
        sort = request.GET.get('sort', None)
        
        # Get paginated groups with search and sorting
        result = await GroupService.get_paginated_groups(page=page, page_size=page_size, search=search, sort=sort)
        
        # Serialize groups using GroupDataSerializer
        groups_serializer = GroupDataSerializer(many=True)
        groups_data = groups_serializer.to_representation(result['groups'])
        
        # Prepare response data with pagination metadata
        response_data = {
            'groups': groups_data,
            'pagination': result['pagination']
        }
        
        # Validate response structure using GroupListDataSerializer
        list_serializer = GroupListDataSerializer(data=response_data)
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
            message="Groups retrieved successfully",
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

