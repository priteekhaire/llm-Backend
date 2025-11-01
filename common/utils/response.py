import traceback
from django.http import JsonResponse


class APIResponse:
    """
    Common API response utility class
    """
    
    @staticmethod
    def success(data=None, message="", status_code=200):
        """
        Success response
        Args:
            data: Response data (dict or list)
            message: Success message
            status_code: HTTP status code (200 or 201)
        Returns:
            JsonResponse with success structure
        """
        response_data = {
            'success': True,
            'message': message,
            'data': data if data is not None else {}
        }
        return JsonResponse(response_data, status=status_code)
    
    @staticmethod
    def error(message="", status_code=400, exception=None):
        """
        Error response
        Args:
            message: Error message
            status_code: HTTP status code (400, 401, 500, etc.)
            exception: Exception object for stacktrace
        Returns:
            JsonResponse with error structure
        """
        stacktrace = ""
        if exception:
            stacktrace = traceback.format_exc()
        
        response_data = {
            'success': False,
            'message': message,
            'data': None,
            'stacktrace': stacktrace
        }
        return JsonResponse(response_data, status=status_code)

