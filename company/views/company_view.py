import json
from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required
from company.services import CompanyService
from company.serializers import (
    CompanyUpdateSerializer,
    CompanyUpdateResponseSerializer
)


def serialize_company(company):
    """Helper function to serialize company object to dict"""
    return {
        'uuid': str(company.uuid),
        'company_name': company.company_name,
        'address_line_1': company.address_line_1,
        'address_line_2': company.address_line_2,
        'country': {
            'uuid': str(company.country.uuid) if company.country else None,
            'name': company.country.name if company.country else None,
        } if company.country else None,
        'state': {
            'uuid': str(company.state.uuid) if company.state else None,
            'name': company.state.name if company.state else None,
        } if company.state else None,
        'is_active': company.is_active,
        'created_at': company.created_at.isoformat() if company.created_at else None,
        'updated_at': company.updated_at.isoformat() if company.updated_at else None,
    }


@extend_schema(
    tags=['Company'],
    summary='Update company details',
    description='Update company details by UUID (Admin only)',
    request=CompanyUpdateSerializer,
    responses={
        200: CompanyUpdateResponseSerializer,
        400: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'}
            }
        },
        403: {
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
async def update_company(request: HttpRequest, uuid: str):
    """
    Async view to update company details by UUID
    Only users with admin role can update company details
    """
    try:
        # Get company_user from auth (set by jwt_auth_required decorator)
        company_user = request.company_user
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = CompanyUpdateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Update company (service will check admin role)
        company = await CompanyService.update_company_by_uuid(
            uuid,
            serializer.validated_data,
            company_user
        )
        
        if not company:
            return APIResponse.error(
                message="Company not found",
                status_code=404
            )
        
        # Serialize company
        company_data = serialize_company(company)
        
        return APIResponse.success(
            data=company_data,
            message="Company updated successfully",
            status_code=200
        )
    
    except ValueError as e:
        error_message = str(e)
        status_code = 403 if "admin" in error_message.lower() else 400
        return APIResponse.error(
            message=error_message,
            status_code=status_code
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

