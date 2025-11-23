import json
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, role_required, http_method_required, UserRole
from users.services import UserService
from users.serializers import UserCreateSerializer, UserUpdateSerializer, UserDataSerializer, UserListDataSerializer


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['POST'])
async def create_user(request: HttpRequest):
    """
    Async view to create a new user and associate with a company
    Only users with superadmin role can create users
    
    Request Body:
        first_name: User's first name (required)
        last_name: User's last name (optional)
        email: User's email (required)
        company_uuid: UUID of the company to associate user with (required)
        role_uuid: UUID of the role (optional, defaults to 'admin' role)
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = UserCreateSerializer(data=body)
        if not serializer.is_valid():
            errors = serializer.errors
            error_message = "Validation failed: " + "; ".join([f"{field}: {', '.join(str(e) for e in err)}" if isinstance(err, list) else f"{field}: {err}" for field, err in errors.items()])
            return APIResponse.error(
                message=error_message,
                status_code=400
            )
        
        # Extract validated data
        validated_data = serializer.validated_data
        
        # Call service to create user with company
        result = await UserService.create_user_with_company(
            first_name=validated_data['first_name'],
            last_name=validated_data.get('last_name', ''),
            email=validated_data['email'],
            company_uuid=validated_data['company_uuid'],
            role_uuid=validated_data.get('role_uuid')
        )
        
        # Serialize user data
        user_serializer = UserDataSerializer()
        user_data = user_serializer.to_representation(result['user'])
        
        return APIResponse.success(
            data=user_data,
            message="User created successfully with default password",
            status_code=201
        )
    
    except json.JSONDecodeError:
        return APIResponse.error(
            message="Invalid JSON in request body",
            status_code=400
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


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['PUT', 'PATCH'])
async def update_user(request: HttpRequest, uuid: str):
    """
    Async view to update a user by UUID
    Only users with superadmin role can update users
    Password cannot be updated through this endpoint
    
    Request Body:
        first_name: User's first name (optional)
        last_name: User's last name (optional)
        email: User's email (optional)
        is_active: User's active status (optional)
        role_uuid: UUID of the role (optional)
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = UserUpdateSerializer(data=body)
        if not serializer.is_valid():
            errors = serializer.errors
            error_message = "Validation failed: " + "; ".join([f"{field}: {', '.join(str(e) for e in err)}" if isinstance(err, list) else f"{field}: {err}" for field, err in errors.items()])
            return APIResponse.error(
                message=error_message,
                status_code=400
            )
        
        # Extract validated data
        validated_data = serializer.validated_data
        
        # Call service to update user
        updated_user = await UserService.update_user_by_uuid(
            user_uuid=uuid,
            data=validated_data
        )
        
        # Serialize user data
        user_serializer = UserDataSerializer()
        user_data = user_serializer.to_representation(updated_user)
        
        return APIResponse.success(
            data=user_data,
            message="User updated successfully",
            status_code=200
        )
    
    except json.JSONDecodeError:
        return APIResponse.error(
            message="Invalid JSON in request body",
            status_code=400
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


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['GET'])
async def list_users(request: HttpRequest):
    """
    Async view to get paginated list of users with optional search, sorting, and filters
    Only users with superadmin role can list users
    
    Query Parameters:
        page: Page number (default: 1)
        page_size: Number of items per page (default: 20, max: 100)
        search: Optional search term (case-insensitive partial match on first_name, last_name, email, username)
        sort: Optional sort parameter in Django native format (e.g., "first_name", "-first_name", "created_at", "-created_at")
              Use "-" prefix for descending order
              Default: -created_at
        company_uuid: Optional filter by company UUID (through CompanyUser relationship)
        group_uuid: Optional filter by group UUID (through CompanyUser -> Company -> Group relationship)
    """
    try:
        # Get pagination, search, sort, and filter parameters from query string
        page = request.GET.get('page', 1)
        page_size = request.GET.get('page_size', 20)
        search = request.GET.get('search', None)
        sort = request.GET.get('sort', None)
        company_uuid = request.GET.get('company_uuid', None)
        group_uuid = request.GET.get('group_uuid', None)
        
        # Get paginated users with search, sorting, and filters
        result = await UserService.get_paginated_users(
            page=page,
            page_size=page_size,
            search=search,
            sort=sort,
            company_uuid=company_uuid,
            group_uuid=group_uuid
        )
        
        # Serialize users using UserDataSerializer
        users_serializer = UserDataSerializer(many=True)
        users_data = users_serializer.to_representation(result['users'])
        
        # Prepare response data with pagination metadata
        response_data = {
            'users': users_data,
            'pagination': result['pagination']
        }
        
        # Validate response structure using UserListDataSerializer
        list_serializer = UserListDataSerializer(data=response_data)
        if not list_serializer.is_valid():
            # This should not happen, but if structure is invalid, return error with details
            return APIResponse.error(
                message=f"Invalid response structure: {str(list_serializer.errors)}",
                status_code=500
            )
        
        # Use validated data from serializer
        validated_data = list_serializer.validated_data
        
        return APIResponse.success(
            data=validated_data,
            message="Users retrieved successfully",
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
