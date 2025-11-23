import json
from django.http import HttpRequest
from common.utils import APIResponse, http_method_required
from users.services import UserService
from users.serializers import UserRegistrationSerializer
from users.repositories import UserRepository


@http_method_required(['POST'])
async def register_user(request: HttpRequest):
    """
    Async view to register a new user with group and company
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = UserRegistrationSerializer(data=body)
        if not serializer.is_valid():
            errors = serializer.errors
            error_message = "Validation failed: " + "; ".join([f"{field}: {', '.join(str(e) for e in err)}" if isinstance(err, list) else f"{field}: {err}" for field, err in errors.items()])
            return APIResponse.error(
                message=error_message,
                status_code=400
            )
        
        # Extract validated data
        validated_data = serializer.validated_data
        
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

