from drf_spectacular.utils import extend_schema
from django.http import HttpRequest
from common.utils import APIResponse
from masters.services import CountryService
from masters.serializers import CountriesListResponseSerializer


@extend_schema(
    tags=['Masters'],
    summary='Get countries list',
    description='Retrieve list of all countries (Public API)',
    responses={
        200: CountriesListResponseSerializer,
        500: {
            'type': 'object',
            'properties': {
                'success': {'type': 'boolean'},
                'message': {'type': 'string'},
                'data': {'type': 'null'},
                'stacktrace': {'type': 'string'}
            }
        }
    }
)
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

