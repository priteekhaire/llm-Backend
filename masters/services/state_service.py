from masters.repositories import StateRepository


class StateService:
    """
    Service for State business logic with async operations
    """
    
    @staticmethod
    async def get_states_by_country_uuid(country_uuid):
        """Get list of states by country UUID"""
        return await StateRepository.get_states_by_country_uuid(country_uuid)

