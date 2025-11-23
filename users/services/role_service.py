from users.repositories import RoleRepository


class RoleService:
    """
    Service for Role business logic with async operations
    """
    
    @staticmethod
    async def get_paginated_roles(page=1, page_size=20, search=None, sort=None):
        """
        Get paginated roles with optional search and sorting
        
        Args:
            page: Page number (1-indexed, default: 1)
            page_size: Number of items per page (default: 20, max: 100)
            search: Optional search term (case-insensitive partial match on name, identifier)
            sort: Optional sort parameter in Django native format (e.g., "name", "-name", "created_at", "-created_at")
                  Use "-" prefix for descending order
                  Allowed values: name, -name, identifier, -identifier, created_at, -created_at
                  Default: -created_at
        
        Returns:
            dict: {
                'roles': list of roles,
                'pagination': {
                    'page': current page,
                    'page_size': items per page,
                    'total_count': total number of roles (after search filter),
                    'total_pages': total number of pages,
                    'has_next': boolean,
                    'has_previous': boolean
                }
            }
        """
        # Validate page and page_size
        page = max(1, int(page)) if page else 1
        page_size = max(1, min(100, int(page_size))) if page_size else 20  # Limit to 100 per page
        
        # Clean search term (strip whitespace, None if empty)
        search_term = search.strip() if search and isinstance(search, str) else None
        search_term = search_term if search_term else None
        
        # Validate sort parameter (Django native format: "field" or "-field")
        sort_by = None
        if sort:
            sort = sort.strip()
            # Allowed sort values
            allowed_sorts = ['name', '-name', 'identifier', '-identifier', 'created_at', '-created_at']
            if sort not in allowed_sorts:
                raise ValueError(f"Invalid sort parameter. Allowed values: {', '.join(allowed_sorts)}")
            sort_by = sort
        else:
            # Default sort: created_at descending
            sort_by = '-created_at'
        
        roles, total_count = await RoleRepository.getPaginated(page, page_size, search=search_term, sort_by=sort_by)
        
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 0
        
        return {
            'roles': roles,
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': total_count,
                'total_pages': total_pages,
                'has_next': page < total_pages,
                'has_previous': page > 1
            }
        }

