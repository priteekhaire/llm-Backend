import json
from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from asgiref.sync import sync_to_async
from common.utils import APIResponse
from users.services import UserService
from users.serializers import UserRegistrationSerializer
from users.repositories import UserRepository


@extend_schema(
    tags=['Users'],
    summary='Register a new user with group and company',
    description='Register a new user with group and company creation in a single transaction',
    request=UserRegistrationSerializer,
    responses={
        201: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {
                    'type': 'object',
                    'properties': {
                        'user': {'type': 'object'},
                        'group': {'type': 'object'},
                        'company': {'type': 'object'},
                        'company_user': {'type': 'object'}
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
async def register_user(request: HttpRequest):
    """
    Async view to register a new user with group and company
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate input data
        def validate_serializer():
            serializer = UserRegistrationSerializer(data=body)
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
        
        # Check if email already exists
        email_exists = await UserRepository.emailExists(validated_data['email'])
        if email_exists:
            return APIResponse.error(
                message="A user with this email already exists.",
                status_code=400
            )
        
        # Call service to register user
        result = await UserService.register_user_with_company(
            group_name=validated_data['group_name'],
            company_name=validated_data['company_name'],
            first_name=validated_data['first_name'],
            last_name=validated_data.get('last_name', ''),
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        # Prepare response data
        response_data = {
            'user': {
                'uuid': str(result['user'].uuid),
                'email': result['user'].email,
                'first_name': result['user'].first_name,
                'last_name': result['user'].last_name,
                'username': result['user'].username
            },
            'group': {
                'uuid': str(result['group'].uuid),
                'group_name': result['group'].group_name
            },
            'company': {
                'uuid': str(result['company'].uuid),
                'company_name': result['company'].company_name
            },
            'company_user': {
                'id': result['company_user'].id,
                'is_active': result['company_user'].is_active
            }
        }
        
        return APIResponse.success(
            data=response_data,
            message="User registered successfully with group and company",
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

