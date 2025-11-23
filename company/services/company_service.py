from company.repositories import CompanyRepository, GroupRepository
from masters.repositories import CountryRepository, StateRepository
from users.repositories import UserRepository


class CompanyService:
    """
    Service for Company business logic with async operations
    """
    
    @staticmethod
    async def update_company_by_uuid(company_uuid, data, company_user=None, company_id=None):
        """
        Update company by UUID
        Role check is handled by @role_required decorator
        For regular users, company_user is required
        For superadmin, company_id can be passed directly
        """
        # Verify the company exists
        company = await CompanyRepository.getByUuid(company_uuid)
        if not company:
            raise ValueError("Company not found")
        
        # For regular users, verify company belongs to their organization
        # Superadmin can update any company
        if company_user:
            if company.id != company_user.company.id:
                raise ValueError("Company does not belong to your organization")
        elif company_id:
            # Superadmin case - verify company_id matches if provided
            if company.id != company_id:
                raise ValueError("Company ID mismatch")
        
        # Convert UUID strings to model instances if provided
        update_data = {}
        
        if 'country_uuid' in data:
            if data['country_uuid']:
                country = await CountryRepository.getByUuid(data['country_uuid'])
                if not country:
                    raise ValueError(f"Country with UUID {data['country_uuid']} not found")
                update_data['country'] = country
            else:
                update_data['country'] = None
        
        if 'state_uuid' in data:
            if data['state_uuid']:
                state = await StateRepository.getByUuid(data['state_uuid'])
                if not state:
                    raise ValueError(f"State with UUID {data['state_uuid']} not found")
                update_data['state'] = state
            else:
                update_data['state'] = None
        
        # Map other fields
        field_mapping = {
            'company_name': 'company_name',
            'address_line_1': 'address_line_1',
            'address_line_2': 'address_line_2',
            'is_active': 'is_active',
        }
        
        for key, field_name in field_mapping.items():
            if key in data:
                update_data[field_name] = data[key]
        
        return await CompanyRepository.updateByUuid(company_uuid, **update_data)
    
    @staticmethod
    async def get_company_by_uuid(company_uuid, company_id):
        """Get company by UUID, verifying it belongs to the company"""
        company = await CompanyRepository.getByUuid(company_uuid)
        if company and company.id == company_id:
            return company
        return None
    
    @staticmethod
    async def create_company(data, user_id):
        """
        Create a new company
        Role check is handled by @role_required decorator
        Only superadmin can create companies
        """
        # Validate and get group
        if 'group_uuid' not in data or not data['group_uuid']:
            raise ValueError("Group UUID is required")
        
        group = await GroupRepository.getByUuid(data['group_uuid'])
        if not group:
            raise ValueError(f"Group with UUID {data['group_uuid']} not found")
        
        # Get user instance
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Convert UUID strings to model instances if provided
        company_data = {
            'group': group,
            'company_name': data.get('company_name'),
            'user': user,
        }
        
        # Handle optional fields
        if 'country_uuid' in data and data['country_uuid']:
            country = await CountryRepository.getByUuid(data['country_uuid'])
            if not country:
                raise ValueError(f"Country with UUID {data['country_uuid']} not found")
            company_data['country'] = country
        
        if 'state_uuid' in data and data['state_uuid']:
            state = await StateRepository.getByUuid(data['state_uuid'])
            if not state:
                raise ValueError(f"State with UUID {data['state_uuid']} not found")
            company_data['state'] = state
        
        # Map other optional fields
        optional_fields = ['address_line_1', 'address_line_2', 'is_active']
        for field in optional_fields:
            if field in data:
                company_data[field] = data[field]
        
        return await CompanyRepository.create(**company_data)
    
    @staticmethod
    async def get_paginated_companies(page=1, page_size=20, search=None, sort=None):
        """
        Get paginated companies with optional search and sorting
        
        Args:
            page: Page number (1-indexed, default: 1)
            page_size: Number of items per page (default: 20, max: 100)
            search: Optional search term (case-insensitive partial match on company_name)
            sort: Optional sort parameter in Django native format (e.g., "company_name", "-company_name")
                  Use "-" prefix for descending order
                  Default: -created_at
        
        Returns:
            dict: {
                'companies': list of companies,
                'pagination': {
                    'page': current page,
                    'page_size': items per page,
                    'total_count': total number of companies (after filters),
                    'total_pages': total number of pages,
                    'has_next': boolean,
                    'has_previous': boolean
                }
            }
        """
        # Validate page and page_size
        page = max(1, int(page)) if page else 1
        page_size = max(1, min(100, int(page_size))) if page_size else 20  # Limit to 100 per page
        
        # Clean search term (strip whitespace, None if empty)
        search_term = search.strip() if search and isinstance(search, str) else None
        search_term = search_term if search_term else None
        
        # Validate sort parameter (Django native format: "field" or "-field")
        sort_by = None
        if sort:
            sort = sort.strip()
            # Define allowed sort values for Company model
            allowed_sorts = ['company_name', '-company_name', 'created_at', '-created_at']
            if sort not in allowed_sorts:
                raise ValueError(f"Invalid sort parameter. Allowed values: {', '.join(allowed_sorts)}")
            sort_by = sort
        else:
            # Default sort: created_at descending
            sort_by = '-created_at'
        
        companies, total_count = await CompanyRepository.getPaginated(page, page_size, search=search_term, sort_by=sort_by)
        
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 0
        
        return {
            'companies': companies,
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': total_count,
                'total_pages': total_pages,
                'has_next': page < total_pages,
                'has_previous': page > 1
            }
        }

