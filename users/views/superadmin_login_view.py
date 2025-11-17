import json
from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from asgiref.sync import sync_to_async
from common.utils import APIResponse
from users.services import UserService
from users.serializers import LoginSerializer


@extend_schema(
    tags=['Users'],
    summary='Superadmin login',
    description='Authenticate superadmin user and generate JWT token. Superadmin can access everything without requiring company-user relationship.',
    request=LoginSerializer,
    responses={
        200: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {
                    'type': 'object',
                    'properties': {
                        'token': {'type': 'string'},
                        'role_identifier': {'type': 'string'}
                    }
                }
            }
        },
        400: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'}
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
async def superadmin_login(request: HttpRequest):
    """
    Async view to authenticate superadmin user and generate JWT token
    This endpoint is specifically for users with role identifier "superadmin"
    and does not require company-user relationship
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate input data
        def validate_serializer():
            serializer = LoginSerializer(data=body)
            is_valid = serializer.is_valid()
            return is_valid, serializer.errors if not is_valid else serializer.validated_data
        
        is_valid, result_data = await sync_to_async(validate_serializer)()
        if not is_valid:
            errors = result_data
            error_message = "Validation failed: " + "; ".join([f"{field}: {', '.join(str(e) for e in err)}" if isinstance(err, list) else f"{field}: {err}" for field, err in errors.items()])
            return APIResponse.error(
                message=error_message,
                status_code=400
            )
        
        # Extract validated data
        validated_data = result_data
        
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

