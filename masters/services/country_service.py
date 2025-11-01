from masters.repositories import CountryRepository


class CountryService:
    """
    Service for Country business logic with async operations
    """
    
    @staticmethod
    async def get_countries():
        """Get list of all countries"""
        return await CountryRepository.get_countries()

