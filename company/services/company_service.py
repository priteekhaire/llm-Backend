from company.repositories import CompanyRepository
from masters.repositories import CountryRepository
from masters.repositories import StateRepository


class CompanyService:
    """
    Service for Company business logic with async operations
    """
    
    @staticmethod
    async def update_company_by_uuid(company_uuid, data, company_user):
        """Update company by UUID, verifying user has admin role"""
        # Check if user has admin role
        if not company_user.role or company_user.role.identifier != 'admin':
            raise ValueError("Only users with admin role can update company details")
        
        # Verify the company exists and belongs to the user's company
        company = await CompanyRepository.getByUuid(company_uuid)
        if not company:
            raise ValueError("Company not found")
        
        if company.id != company_user.company.id:
            raise ValueError("Company does not belong to your organization")
        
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

