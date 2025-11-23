import json
from django.http import HttpRequest
from common.utils import APIResponse, jwt_auth_required, role_required, http_method_required, UserRole
from company.services import CompanyService
from company.serializers import (
    CompanyCreateSerializer,
    CompanyUpdateSerializer,
    CompanyDataSerializer,
    CompanyListDataSerializer
)


def serialize_company(company):
    """Helper function to serialize company object using CompanyDataSerializer"""
    serializer = CompanyDataSerializer()
    return serializer.to_representation(company)


@jwt_auth_required
@role_required([UserRole.ADMIN, UserRole.SUPERADMIN])
@http_method_required(['PUT', 'PATCH'])
async def update_company(request: HttpRequest, uuid: str):
    """
    Async view to update company details by UUID
    Only users with admin or superadmin role can update company details
    """
    try:
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = CompanyUpdateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Update company (role check handled by @role_required decorator)
        # Pass company_user for regular users, company_id for superadmin
        company = await CompanyService.update_company_by_uuid(
            uuid,
            serializer.validated_data,
            company_user=request.company_user,
            company_id=request.company_id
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
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError as e:
        return APIResponse.error(
            message=f"Invalid JSON in request body: {str(e)}",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )




@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['POST'])
async def create_company(request: HttpRequest):
    """
    Async view to create a new company
    Only users with superadmin role can create companies
    """
    try:
        # Get user_id from auth
        user_id = request.user_id
        
        # Parse request body
        body = json.loads(request.body)
        
        # Validate request data
        serializer = CompanyCreateSerializer(data=body)
        if not serializer.is_valid():
            return APIResponse.error(
                message="Invalid request data",
                status_code=400
            )
        
        # Create company (role check handled by @role_required decorator)
        company = await CompanyService.create_company(
            serializer.validated_data,
            user_id
        )
        
        # Serialize company
        company_data = serialize_company(company)
        
        return APIResponse.success(
            data=company_data,
            message="Company created successfully",
            status_code=201
        )
    
    except ValueError as e:
        return APIResponse.error(
            message=str(e),
            status_code=400
        )
    except json.JSONDecodeError as e:
        return APIResponse.error(
            message=f"Invalid JSON in request body: {str(e)}",
            status_code=400
        )
    except Exception as e:
        return APIResponse.error(
            message=str(e),
            status_code=500,
            exception=e
        )


@jwt_auth_required
@role_required([UserRole.SUPERADMIN])
@http_method_required(['GET'])
async def list_companies(request: HttpRequest):
    """
    Async view to get paginated list of all companies with optional search and sorting
    Only users with superadmin role can list companies
    
    Query Parameters:
        page: Page number (default: 1)
        page_size: Number of items per page (default: 20, max: 100)
        search: Optional search term (case-insensitive partial match on company_name)
        sort: Optional sort parameter in Django native format (e.g., "company_name", "-company_name")
              Use "-" prefix for descending order
              Default: -created_at
    """
    try:
        # Get pagination, search, and sort parameters from query string
        page = request.GET.get('page', 1)
        page_size = request.GET.get('page_size', 20)
        search = request.GET.get('search', None)
        sort = request.GET.get('sort', None)
        
        # Get paginated companies with search and sorting
        result = await CompanyService.get_paginated_companies(page=page, page_size=page_size, search=search, sort=sort)
        
        # Serialize companies using CompanyDataSerializer
        companies_serializer = CompanyDataSerializer(many=True)
        companies_data = companies_serializer.to_representation(result['companies'])
        
        # Prepare response data with pagination metadata
        response_data = {
            'companies': companies_data,
            'pagination': result['pagination']
        }
        
        # Validate response structure using CompanyListDataSerializer
        list_serializer = CompanyListDataSerializer(data=response_data)
        if not list_serializer.is_valid():
            # This should not happen, but if structure is invalid, return error
            return APIResponse.error(
                message="Invalid response structure",
                status_code=500
            )
        
        # Use validated data from serializer
        validated_data = list_serializer.validated_data
        
        return APIResponse.success(
            data=validated_data,
            message="Companies retrieved successfully",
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