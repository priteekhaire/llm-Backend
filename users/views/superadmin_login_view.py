import json
from django.http import HttpRequest
from common.utils import APIResponse, http_method_required
from users.services import UserService
from users.serializers import LoginSerializer


@http_method_required(['POST'])
async def superadmin_login(request: HttpRequest):
    """
    Async view to authenticate superadmin user and generate JWT token
    This endpoint is specifically for users with role identifier "superadmin"
    and does not require company-user relationship
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = LoginSerializer(data=body)
        if not serializer.is_valid():
            errors = serializer.errors
            error_message = "Validation failed: " + "; ".join([f"{field}: {', '.join(str(e) for e in err)}" if isinstance(err, list) else f"{field}: {err}" for field, err in errors.items()])
            return APIResponse.error(
                message=error_message,
                status_code=400
            )
        
        # Extract validated data
        validated_data = serializer.validated_data
        
        # Call service to login superadmin user
        result = await UserService.login_superadmin(
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        return APIResponse.success(
            data=result,
            message="Superadmin login successful",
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
            status_code=401
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )

