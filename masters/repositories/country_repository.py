from asgiref.sync import sync_to_async
from masters.models import Country


class CountryRepository:
    """
    Repository for Country model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def get_countries():
        """Get list of all countries"""
        return list(Country.objects.all())
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get country by UUID"""
        try:
            return Country.objects.get(uuid=uuid)
        except Country.DoesNotExist:
            return None

