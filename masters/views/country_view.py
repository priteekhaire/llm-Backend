from django.http import HttpRequest
from common.utils import APIResponse, http_method_required
from masters.services import CountryService


@http_method_required(['GET'])
async def get_countries(request: HttpRequest):
    """
    Async view to get list of all countries
    """
    try:
        countries = await CountryService.get_countries()
        countries_data = [
            {
                'uuid': str(country.uuid),
                'name': country.name,
                'created_at': country.created_at.isoformat() if country.created_at else None,
                'updated_at': country.updated_at.isoformat() if country.updated_at else None,
            }
            for country in countries
        ]
        return APIResponse.success(data={'countries': countries_data}, message="Countries retrieved successfully")
    except Exception as e:
        return APIResponse.error(message=str(e), status_code=500, exception=e)

