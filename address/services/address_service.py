from address.repositories import AddressRepository
from masters.repositories import CountryRepository
from masters.repositories import StateRepository
from company.repositories import CompanyRepository
from users.repositories import UserRepository
import uuid as uuid_module


class AddressService:
    """
    Service for Address business logic with async operations
    """
    
    @staticmethod
    async def get_address_by_uuid(address_uuid, company_id):
        """Get address by UUID, verifying it belongs to the company"""
        address = await AddressRepository.getByUuid(address_uuid)
        if address and address.company_id == company_id:
            return address
        return None
    
    @staticmethod
    async def get_all_addresses(company_id):
        """Get all addresses for a company"""
        return await AddressRepository.getAll(company_id)
    
    @staticmethod
    async def create_address(data, company_id, user_id):
        """Create a new address"""
        # Convert UUID strings to model instances
        country = None
        if data.get('country_uuid'):
            country = await CountryRepository.getByUuid(data['country_uuid'])
            if not country:
                raise ValueError(f"Country with UUID {data['country_uuid']} not found")
        
        state = None
        if data.get('state_uuid'):
            state = await StateRepository.getByUuid(data['state_uuid'])
            if not state:
                raise ValueError(f"State with UUID {data['state_uuid']} not found")
        
        # Get company instance
        company = await CompanyRepository.getById(company_id)
        if not company:
            raise ValueError(f"Company with ID {company_id} not found")
        
        # Get user instance
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Prepare address data
        address_data = {
            'address_type': data.get('address_type'),
            'address_title': data.get('address_title'),
            'name': data.get('name'),
            'forename': data.get('forename'),
            'street_or_number': data.get('street_or_number'),
            'district': data.get('district'),
            'country': country,
            'state': state,
            'status': data.get('status'),
            'processing_indicator_1': data.get('processing_indicator_1'),
            'processing_indicator_2': data.get('processing_indicator_2'),
            'processing_indicator_3': data.get('processing_indicator_3'),
            'processing_indicator_4': data.get('processing_indicator_4'),
            'telephone_prefix': data.get('telephone_prefix'),
            'telephone_number': data.get('telephone_number'),
            'fax_prefix': data.get('fax_prefix'),
            'fax_number': data.get('fax_number'),
            'mobile_prefix': data.get('mobile_prefix'),
            'mobile_number': data.get('mobile_number'),
            'is_active': data.get('is_active', True),
            'company': company,
            'created_by': user,
            'updated_by': user,
        }
        
        return await AddressRepository.create(**address_data)
    
    @staticmethod
    async def update_address_by_uuid(address_uuid, data, company_id, user_id):
        """Update address by UUID, verifying it belongs to the company"""
        # First verify the address exists and belongs to the company
        address = await AddressRepository.getByUuid(address_uuid)
        if not address:
            return None
        
        if address.company_id != company_id:
            raise ValueError("Address does not belong to your company")
        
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
        
        # Get user instance for updated_by
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Map other fields
        field_mapping = {
            'address_type': 'address_type',
            'address_title': 'address_title',
            'name': 'name',
            'forename': 'forename',
            'street_or_number': 'street_or_number',
            'district': 'district',
            'status': 'status',
            'processing_indicator_1': 'processing_indicator_1',
            'processing_indicator_2': 'processing_indicator_2',
            'processing_indicator_3': 'processing_indicator_3',
            'processing_indicator_4': 'processing_indicator_4',
            'telephone_prefix': 'telephone_prefix',
            'telephone_number': 'telephone_number',
            'fax_prefix': 'fax_prefix',
            'fax_number': 'fax_number',
            'mobile_prefix': 'mobile_prefix',
            'mobile_number': 'mobile_number',
            'is_active': 'is_active',
        }
        
        for key, field_name in field_mapping.items():
            if key in data:
                update_data[field_name] = data[key]
        
        # Always update updated_by and updated_at
        update_data['updated_by'] = user
        
        return await AddressRepository.updateByUuid(address_uuid, **update_data)
    
    @staticmethod
    async def delete_address_by_uuid(address_uuid, company_id):
        """Delete address by UUID, verifying it belongs to the company"""
        # First verify the address exists and belongs to the company
        address = await AddressRepository.getByUuid(address_uuid)
        if not address:
            return False
        
        if address.company_id != company_id:
            raise ValueError("Address does not belong to your company")
        
        return await AddressRepository.deleteByUuid(address_uuid)

