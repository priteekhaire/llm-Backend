from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, http_method_required
from users.services import UserService


@jwt_auth_required
@http_method_required(['GET'])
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

