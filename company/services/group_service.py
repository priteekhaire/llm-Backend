from company.repositories import GroupRepository
from users.repositories import UserRepository


class GroupService:
    """
    Service for Group business logic with async operations
    """
    
    @staticmethod
    async def create_group(data, user_id):
        """
        Create a new group
        Role check is handled by @role_required decorator
        Only superadmin can create groups
        """
        # Get user instance
        user = await UserRepository.getById(user_id)
        if not user:
            raise ValueError(f"User with ID {user_id} not found")
        
        # Prepare group data
        group_data = {
            'group_name': data.get('group_name'),
            'user': user,
        }
        
        # Handle optional fields
        if 'is_active' in data:
            group_data['is_active'] = data['is_active']
        
        return await GroupRepository.create(**group_data)
    
    @staticmethod
    async def update_group_by_uuid(group_uuid, data):
        """
        Update group by UUID
        Role check is handled by @role_required decorator
        Only superadmin can update groups
        """
        # Verify the group exists
        group = await GroupRepository.getByUuid(group_uuid)
        if not group:
            raise ValueError("Group not found")
        
        # Prepare update data
        update_data = {}
        
        # Map fields
        field_mapping = {
            'group_name': 'group_name',
            'is_active': 'is_active',
        }
        
        for key, field_name in field_mapping.items():
            if key in data:
                update_data[field_name] = data[key]
        
        return await GroupRepository.updateByUuid(group_uuid, **update_data)
    
    @staticmethod
    async def get_all_groups():
        """Get all groups"""
        return await GroupRepository.getAll()
    
    @staticmethod
    async def get_paginated_groups(page=1, page_size=20, search=None, sort=None):
        """
        Get paginated groups with optional search and sorting
        
        Args:
            page: Page number (1-indexed, default: 1)
            page_size: Number of items per page (default: 20, max: 100)
            search: Optional search term to filter by group_name (case-insensitive partial match)
            sort: Optional sort parameter in Django native format (e.g., "group_name", "-group_name", "created_at", "-created_at")
                  Use "-" prefix for descending order
                  Allowed values: group_name, -group_name, created_at, -created_at
                  Default: -created_at
        
        Returns:
            dict: {
                'groups': list of groups,
                'pagination': {
                    'page': current page,
                    'page_size': items per page,
                    'total_count': total number of groups (after search filter),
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
            allowed_sorts = ['group_name', '-group_name', 'created_at', '-created_at']
            if sort not in allowed_sorts:
                raise ValueError(f"Invalid sort parameter. Allowed values: {', '.join(allowed_sorts)}")
            sort_by = sort
        else:
            # Default sort: created_at descending
            sort_by = '-created_at'
        
        groups, total_count = await GroupRepository.getPaginated(page, page_size, search=search_term, sort_by=sort_by)
        
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 0
        
        return {
            'groups': groups,
            'pagination': {
                'page': page,
                'page_size': page_size,
                'total_count': total_count,
                'total_pages': total_pages,
                'has_next': page < total_pages,
                'has_previous': page > 1
            }
        }

