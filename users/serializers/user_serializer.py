from rest_framework import serializers
from common.serializers import PaginationDataSerializer


class UserBaseSerializer(serializers.Serializer):
    """Base serializer with common fields for User Create and Update"""
    first_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    last_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    email = serializers.EmailField(required=False, allow_null=True, error_messages={
        'invalid': 'Please provide a valid email address.'
    })
    is_active = serializers.BooleanField(required=False)
    role_uuid = serializers.UUIDField(required=False, allow_null=True)


class UserCreateSerializer(UserBaseSerializer):
    """Request serializer for creating a user by superadmin"""
    first_name = serializers.CharField(max_length=255, required=True, error_messages={
        'required': 'First name is required.',
        'blank': 'First name cannot be blank.'
    })
    email = serializers.EmailField(required=True, error_messages={
        'required': 'Email is required.',
        'blank': 'Email cannot be blank.',
        'invalid': 'Please provide a valid email address.'
    })
    company_uuid = serializers.UUIDField(required=True, error_messages={
        'required': 'Company UUID is required.',
        'null': 'Company UUID cannot be null.',
        'invalid': 'Please provide a valid UUID for company.'
    })


class UserUpdateSerializer(UserBaseSerializer):
    """Request serializer for updating a user by superadmin (password cannot be updated)"""
    pass


class UserDataSerializer(serializers.Serializer):
    """Serializer for user data in response"""
    uuid = serializers.CharField()
    email = serializers.CharField()
    first_name = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    last_name = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    username = serializers.CharField()
    is_active = serializers.BooleanField()
    role_uuid = serializers.CharField(required=False, allow_null=True)
    role_name = serializers.CharField(required=False, allow_null=True)
    group_uuid = serializers.CharField(required=False, allow_null=True)
    group_name = serializers.CharField(required=False, allow_null=True)
    company_uuid = serializers.CharField(required=False, allow_null=True)
    company_name = serializers.CharField(required=False, allow_null=True)
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)
    
    def to_representation(self, instance):
        """Convert model instance or dict to serializer representation"""
        if hasattr(instance, 'uuid'):
            # It's a model instance
            # Get active company_user (or first one if no active)
            # Access prefetched company_users from cache to avoid async database queries
            company_user = None
            # Check if prefetched objects are available in cache
            if hasattr(instance, '_prefetched_objects_cache') and 'company_users' in instance._prefetched_objects_cache:
                # Use prefetched objects from cache (already loaded, no database query)
                company_users_list = list(instance._prefetched_objects_cache['company_users'])
                # Try to get active company_user first
                company_user = next((cu for cu in company_users_list if cu.is_active), None)
                # If no active, get the first one
                if not company_user and company_users_list:
                    company_user = company_users_list[0]
            
            # Extract company and group information
            group_uuid = None
            group_name = None
            company_uuid = None
            company_name = None
            
            if company_user and hasattr(company_user, 'company') and company_user.company:
                company = company_user.company
                company_uuid = str(company.uuid) if company.uuid else None
                company_name = company.company_name if company.company_name else None
                
                if hasattr(company, 'group') and company.group:
                    group_uuid = str(company.group.uuid) if company.group.uuid else None
                    group_name = company.group.group_name if company.group.group_name else None
            
            # Extract role information (already loaded via select_related)
            role_uuid = None
            role_name = None
            if hasattr(instance, 'role') and instance.role:
                role_uuid = str(instance.role.uuid) if instance.role.uuid else None
                role_name = instance.role.name if instance.role.name else None
            
            return {
                'uuid': str(instance.uuid),
                'email': instance.email,
                'first_name': instance.first_name,
                'last_name': instance.last_name,
                'username': instance.username,
                'is_active': instance.is_active,
                'role_uuid': role_uuid,
                'role_name': role_name,
                'group_uuid': group_uuid,
                'group_name': group_name,
                'company_uuid': company_uuid,
                'company_name': company_name,
                'created_at': instance.created_at.isoformat() if instance.created_at else None,
                'updated_at': instance.updated_at.isoformat() if instance.updated_at else None,
            }
        else:
            # It's already a dict, use parent implementation
            return super().to_representation(instance)


class UserListDataSerializer(serializers.Serializer):
    """Serializer for user list data with pagination"""
    users = UserDataSerializer(many=True)
    pagination = PaginationDataSerializer()

