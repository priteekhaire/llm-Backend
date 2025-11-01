from asgiref.sync import sync_to_async
from masters.models import State


class StateRepository:
    """
    Repository for State model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def get_states_by_country_uuid(country_uuid):
        """Get list of states by country UUID"""
        return list(State.objects.select_related('country').filter(country__uuid=country_uuid))
    
    @staticmethod
    @sync_to_async
    def getByUuid(uuid):
        """Get state by UUID"""
        try:
            return State.objects.select_related('country').get(uuid=uuid)
        except State.DoesNotExist:
            return None

