from address.repositories import AddressBankRepository, AddressRepository
from masters.repositories import CountryRepository
from company.repositories import CompanyRepository
from users.repositories import UserRepository


class AddressBankService:
    """
    Service for AddressBank business logic with async operations
    """
    
    @staticmethod
    async def get_address_bank_by_uuid(address_bank_uuid, company_id):
        """Get address bank by UUID, verifying it belongs to the company"""
        address_bank = await AddressBankRepository.getByUuid(address_bank_uuid)
        if address_bank and address_bank.company_id == company_id:
            return address_bank
        return None
    
    @staticmethod
    async def get_all_address_banks(company_id):
        """Get all address banks for a company"""
        return await AddressBankRepository.getAll(company_id)
    
    @staticmethod
    async def get_address_banks_by_address_uuid(address_uuid, company_id):
        """Get all address banks for a specific address"""
        # First verify the address exists and belongs to the company
        address = await AddressRepository.getByUuid(address_uuid)
        if not address:
            return None
        
        if address.company_id != company_id:
            raise ValueError("Address does not belong to your company")
        
        return await AddressBankRepository.getByAddressUuid(address_uuid, company_id)
    
    @staticmethod
    async def create_address_bank(data, address_uuid, company_id, user_id):
        """Create a new address bank"""
        # Verify the address exists and belongs to the company
        address = await AddressRepository.getByUuid(address_uuid)
        if not address:
            raise ValueError(f"Address with UUID {address_uuid} not found")
        
        if address.company_id != company_id:
            raise ValueError("Address does not belong to your company")
        
        # Convert UUID strings to model instances
        country = None
        if data.get('country_uuid'):
            country = await CountryRepository.getByUuid(data['country_uuid'])
            if not country:
                raise ValueError(f"Country with UUID {data['country_uuid']} not found")
        
        # Get company instance
        company = await CompanyRepository.getById(company_id)
        if not company:
            raise ValueError(f"Company with ID {company_id} not found")
        
        # Get user instance
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Prepare address bank data
        address_bank_data = {
            'address': address,
            'bank_name': data.get('bank_name'),
            'bin': data.get('bin'),
            'bic': data.get('bic'),
            'country': country,
            'company': company,
            'created_by': user,
            'updated_by': user,
        }
        
        return await AddressBankRepository.create(**address_bank_data)
    
    @staticmethod
    async def update_address_bank_by_uuid(address_bank_uuid, data, company_id, user_id):
        """Update address bank by UUID, verifying it belongs to the company"""
        # First verify the address bank exists and belongs to the company
        address_bank = await AddressBankRepository.getByUuid(address_bank_uuid)
        if not address_bank:
            return None
        
        if address_bank.company_id != company_id:
            raise ValueError("Address bank does not belong to your company")
        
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
        
        # Get user instance for updated_by
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Map other fields
        field_mapping = {
            'bank_name': 'bank_name',
            'bin': 'bin',
            'bic': 'bic',
        }
        
        for key, field_name in field_mapping.items():
            if key in data:
                update_data[field_name] = data[key]
        
        # Always update updated_by
        update_data['updated_by'] = user
        
        return await AddressBankRepository.updateByUuid(address_bank_uuid, **update_data)
    
    @staticmethod
    async def delete_address_bank_by_uuid(address_bank_uuid, company_id):
        """Delete address bank by UUID, verifying it belongs to the company"""
        # First verify the address bank exists and belongs to the company
        address_bank = await AddressBankRepository.getByUuid(address_bank_uuid)
        if not address_bank:
            return False
        
        if address_bank.company_id != company_id:
            raise ValueError("Address bank does not belong to your company")
        
        return await AddressBankRepository.deleteByUuid(address_bank_uuid)

