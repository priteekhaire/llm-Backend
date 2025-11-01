"""
Custom CSRF middleware that replaces Django's default CSRF middleware
This version exempts API endpoints from CSRF checking for async views
"""
from django.middleware.csrf import CsrfViewMiddleware


class DisableCSRFOnAPI(CsrfViewMiddleware):
    """
    Custom CSRF middleware that skips CSRF checking for API endpoints
    Inherits from Django's CsrfViewMiddleware but overrides the check
    """
    
    def process_view(self, request, callback, callback_args, callback_kwargs):
        # Check if the request is for an API endpoint
        if request.path.startswith('/api/'):
            # Skip CSRF checking for API endpoints
            return None
        
        # For non-API endpoints, use the parent class's CSRF checking
        return super().process_view(request, callback, callback_args, callback_kwargs)

