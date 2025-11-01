from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required
from users.services import UserService


@extend_schema(
    tags=['Users'],
    summary='Get user profile',
    description='Get authenticated user profile with company and group information',
    responses={
        200: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {
                    'type': 'object',
                    'properties': {
                        'user': {
                            'type': 'object',
                            'properties': {
                                'uuid': {'type': 'string'},
                                'email': {'type': 'string'},
                                'first_name': {'type': 'string'},
                                'last_name': {'type': 'string'},
                                'username': {'type': 'string'},
                                'is_active': {'type': 'boolean'}
                            }
                        },
                        'company': {
                            'type': 'object',
                            'properties': {
                                'uuid': {'type': 'string'},
                                'company_name': {'type': 'string'},
                                'is_active': {'type': 'boolean'}
                            }
                        },
                        'group': {
                            'type': 'object',
                            'properties': {
                                'uuid': {'type': 'string'},
                                'group_name': {'type': 'string'},
                                'is_active': {'type': 'boolean'}
                            }
                        },
                        'role': {
                            'type': 'object',
                            'properties': {
                                'identifier': {'type': 'string'},
                                'name': {'type': 'string'}
                            }
                        }
                    }
                }
            }
        },
        401: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'}
            }
        },
        500: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'},
                'stacktrace': {'type': 'string'}
            }
        }
    }
)
@jwt_auth_required
async def profile(request: HttpRequest):
    """
    Async view to get authenticated user profile
    """
    try:
        # Get user from request (set by jwt_auth_required decorator)
        user = request.user
        
        # Get user profile from service
        profile_data = await UserService.get_user_profile(user)
        
        return APIResponse.success(
            data=profile_data,
            message="Profile retrieved successfully",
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

