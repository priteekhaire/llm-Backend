import json
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required
from address.services import AddressBankService
from address.serializers import (
    AddressBankCreateSerializer,
    AddressBankUpdateSerializer
)


def serialize_address_bank(address_bank):
    """Helper function to serialize address bank object to dict"""
    return {
        'uuid': str(address_bank.uuid),
        'bank_name': address_bank.bank_name,
        'bin': address_bank.bin,
        'bic': address_bank.bic,
        'country': {
            'uuid': str(address_bank.country.uuid) if address_bank.country else None,
            'name': address_bank.country.name if address_bank.country else None,
        } if address_bank.country else None,
        'address': {
            'uuid': str(address_bank.address.uuid) if address_bank.address else None,
            'name': address_bank.address.name if address_bank.address else None,
        } if address_bank.address else None,
        'created_at': address_bank.created_at.isoformat() if address_bank.created_at else None,
        'updated_at': address_bank.updated_at.isoformat() if address_bank.updated_at else None,
    }


@jwt_auth_required
async def create_address_bank(request: HttpRequest, address_uuid: str):
    """
    Async view to create a new address bank for an address
    """
    try:
        # Get company_id and user_id from auth
        company_id = request.company_id
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = AddressBankCreateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Create address bank
        address_bank = await AddressBankService.create_address_bank(
            serializer.validated_data,
            address_uuid,
            company_id,
            user_id
        )
        
        # Serialize address bank
        address_bank_data = serialize_address_bank(address_bank)
        
        return APIResponse.success(
            data=address_bank_data,
            message="Address bank created successfully",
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
async def get_address_bank_detail(request: HttpRequest, uuid: str):
    """
    Async view to get address bank details by UUID
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Get address bank
        address_bank = await AddressBankService.get_address_bank_by_uuid(uuid, company_id)
        
        if not address_bank:
            return APIResponse.error(
                message="Address bank not found",
                status_code=404
            )
        
        # Serialize address bank
        address_bank_data = serialize_address_bank(address_bank)
        
        return APIResponse.success(
            data=address_bank_data,
            message="Address bank retrieved successfully",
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
async def list_address_banks(request: HttpRequest):
    """
    Async view to get list of address banks
    If address_uuid query parameter is provided, returns banks for that address, otherwise all banks for company
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Get address_uuid from query parameters
        address_uuid = request.GET.get('address_uuid', None)
        
        # Get address banks
        if address_uuid:
            address_banks = await AddressBankService.get_address_banks_by_address_uuid(address_uuid, company_id)
            if address_banks is None:
                return APIResponse.error(
                    message="Address not found",
                    status_code=404
                )
        else:
            address_banks = await AddressBankService.get_all_address_banks(company_id)
        
        # Serialize address banks
        address_banks_data = [serialize_address_bank(ab) for ab in address_banks]
        
        return APIResponse.success(
            data={'address_banks': address_banks_data},
            message="Address banks retrieved successfully",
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
async def update_address_bank(request: HttpRequest, uuid: str):
    """
    Async view to update address bank by UUID
    """
    try:
        # Get company_id and user_id from auth
        company_id = request.company_id
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = AddressBankUpdateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Update address bank
        address_bank = await AddressBankService.update_address_bank_by_uuid(
            uuid,
            serializer.validated_data,
            company_id,
            user_id
        )
        
        if not address_bank:
            return APIResponse.error(
                message="Address bank not found",
                status_code=404
            )
        
        # Serialize address bank
        address_bank_data = serialize_address_bank(address_bank)
        
        return APIResponse.success(
            data=address_bank_data,
            message="Address bank updated successfully",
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
async def delete_address_bank(request: HttpRequest, uuid: str):
    """
    Async view to delete address bank by UUID
    """
    try:
        # Get company_id from auth
        company_id = request.company_id
        
        # Delete address bank
        deleted = await AddressBankService.delete_address_bank_by_uuid(uuid, company_id)
        
        if not deleted:
            return APIResponse.error(
                message="Address bank not found",
                status_code=404
            )
        
        return APIResponse.success(
            data=None,
            message="Address bank deleted successfully",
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

