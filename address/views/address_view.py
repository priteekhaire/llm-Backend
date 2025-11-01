import json
from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required
from address.services import AddressService
from address.serializers import (
    AddressCreateSerializer,
    AddressUpdateSerializer,
    AddressDetailResponseSerializer,
    AddressListResponseSerializer,
    AddressCreateResponseSerializer
)


def serialize_address(address):
    """Helper function to serialize address object to dict"""
    return {
        'uuid': str(address.uuid),
        'address_type': address.address_type,
        'address_title': address.address_title,
        'name': address.name,
        'forename': address.forename,
        'street_or_number': address.street_or_number,
        'district': address.district,
        'country': {
            'uuid': str(address.country.uuid) if address.country else None,
            'name': address.country.name if address.country else None,
        } if address.country else None,
        'state': {
            'uuid': str(address.state.uuid) if address.state else None,
            'name': address.state.name if address.state else None,
        } if address.state else None,
        'status': address.status,
        'processing_indicator_1': address.processing_indicator_1,
        'processing_indicator_2': address.processing_indicator_2,
        'processing_indicator_3': address.processing_indicator_3,
        'processing_indicator_4': address.processing_indicator_4,
        'telephone_prefix': address.telephone_prefix,
        'telephone_number': address.telephone_number,
        'fax_prefix': address.fax_prefix,
        'fax_number': address.fax_number,
        'mobile_prefix': address.mobile_prefix,
        'mobile_number': address.mobile_number,
        'is_active': address.is_active,
        'created_at': address.created_at.isoformat() if address.created_at else None,
        'updated_at': address.updated_at.isoformat() if address.updated_at else None,
    }


@extend_schema(
    tags=['Address'],
    summary='Create address',
    description='Create a new address',
    request=AddressCreateSerializer,
    responses={
        201: AddressCreateResponseSerializer,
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
@jwt_auth_required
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


@extend_schema(
    tags=['Address'],
    summary='Get address detail',
    description='Get address details by UUID',
    responses={
        200: AddressDetailResponseSerializer,
        404: {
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
@jwt_auth_required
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


@extend_schema(
    tags=['Address'],
    summary='List addresses',
    description='Get list of all addresses for the company',
    responses={
        200: AddressListResponseSerializer,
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


@extend_schema(
    tags=['Address'],
    summary='Update address',
    description='Update address by UUID',
    request=AddressUpdateSerializer,
    responses={
        200: AddressDetailResponseSerializer,
        400: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'}
            }
        },
        404: {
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
@jwt_auth_required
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


@extend_schema(
    tags=['Address'],
    summary='Delete address',
    description='Delete address by UUID',
    responses={
        200: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'}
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
        404: {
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
@jwt_auth_required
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

