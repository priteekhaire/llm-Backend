import json
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, role_required, http_method_required, UserRole
from address.services import AddressService
from address.serializers import (
    AddressCreateSerializer,
    AddressUpdateSerializer,
    AddressDataSerializer
)


def serialize_address(address):
    """Helper function to serialize address object using AddressDataSerializer"""
    serializer = AddressDataSerializer()
    return serializer.to_representation(address)


@jwt_auth_required
@http_method_required(['POST'])
async def create_address(request: HttpRequest):
    """
    Async view to create a new address
    """
    try:
        # Get company_id and user_id from auth
        company_id = request.company_id
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = AddressCreateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Create address
        address = await AddressService.create_address(
            serializer.validated_data,
            company_id,
            user_id
        )
        
        # Serialize address
        address_data = serialize_address(address)
        
        return APIResponse.success(
            data=address_data,
            message="Address created successfully",
            status_code=201
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError:
        return APIResponse.error(
            message="Invalid JSON in request body",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@http_method_required(['GET'])
async def get_address_detail(request: HttpRequest, uuid: str):
    """
    Async view to get address details by UUID
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Get address
        address = await AddressService.get_address_by_uuid(uuid, company_id)
        
        if not address:
            return APIResponse.error(
                message="Address not found",
                status_code=404
            )
        
        # Serialize address
        address_data = serialize_address(address)
        
        return APIResponse.success(
            data=address_data,
            message="Address retrieved successfully",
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


@jwt_auth_required
@role_required([UserRole.ADMIN, UserRole.SUPERADMIN])
@http_method_required(['GET'])
async def list_addresses(request: HttpRequest):
    """
    Async view to get list of all addresses for the company
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Get all addresses
        addresses = await AddressService.get_all_addresses(company_id)
        
        # Serialize addresses
        addresses_data = [serialize_address(address) for address in addresses]
        
        return APIResponse.success(
            data={'addresses': addresses_data},
            message="Addresses retrieved successfully",
            status_code=200
        )
    
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@http_method_required(['PUT', 'PATCH'])
async def update_address(request: HttpRequest, uuid: str):
    """
    Async view to update address by UUID
    """
    try:
        # Get company_id and user_id from auth
        company_id = request.company_id
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = AddressUpdateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Update address
        address = await AddressService.update_address_by_uuid(
            uuid,
            serializer.validated_data,
            company_id,
            user_id
        )
        
        if not address:
            return APIResponse.error(
                message="Address not found",
                status_code=404
            )
        
        # Serialize address
        address_data = serialize_address(address)
        
        return APIResponse.success(
            data=address_data,
            message="Address updated successfully",
            status_code=200
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError:
        return APIResponse.error(
            message="Invalid JSON in request body",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@http_method_required(['DELETE'])
async def delete_address(request: HttpRequest, uuid: str):
    """
    Async view to delete address by UUID
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Delete address
        deleted = await AddressService.delete_address_by_uuid(uuid, company_id)
        
        if not deleted:
            return APIResponse.error(
                message="Address not found",
                status_code=404
            )
        
        return APIResponse.success(
            data=None,
            message="Address deleted successfully",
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

