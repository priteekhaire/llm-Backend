from django.http import HttpRequest
from common.utils import APIResponse, http_method_required
from masters.services import StateService


@http_method_required(['GET'])
async def get_states_by_country_uuid(request: HttpRequest, country_uuid: str):
    """
    Async view to get list of states by country UUID
    """
    try:
        states = await StateService.get_states_by_country_uuid(country_uuid)
        states_data = [
            {
                'uuid': str(state.uuid),
                'name': state.name,
                'country': {
                    'uuid': str(state.country.uuid),
                    'name': state.country.name
                },
                'created_at': state.created_at.isoformat() if state.created_at else None,
                'updated_at': state.updated_at.isoformat() if state.updated_at else None,
            }
            for state in states
        ]
        return APIResponse.success(data={'states': states_data}, message="States retrieved successfully")
    except Exception as e:
        return APIResponse.error(message=str(e), status_code=500, exception=e)

