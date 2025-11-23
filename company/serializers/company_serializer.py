from rest_framework import serializers
from common.serializers import PaginationDataSerializer


class CompanyBaseSerializer(serializers.Serializer):
    """Base serializer with common fields for Company Create and Update"""
    company_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    address_line_1 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    address_line_2 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)
    state_uuid = serializers.UUIDField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)


class CompanyCreateSerializer(CompanyBaseSerializer):
    """Request serializer for creating a company"""
    group_uuid = serializers.UUIDField(required=True, error_messages={
        'required': 'Group UUID is required.',
        'null': 'Group UUID cannot be null.',
        'invalid': 'Please provide a valid UUID for group.'
    })
    company_name = serializers.CharField(max_length=255, required=True, error_messages={
        'required': 'Company name is required.',
        'blank': 'Company name cannot be blank.'
    })


class CompanyUpdateSerializer(CompanyBaseSerializer):
    """Request serializer for updating a company"""
    pass


class CompanyDataSerializer(serializers.Serializer):
    """Serializer for company data in response"""
    uuid = serializers.CharField()
    company_name = serializers.CharField()
    address_line_1 = serializers.CharField(required=False, allow_null=True)
    address_line_2 = serializers.CharField(required=False, allow_null=True)
    group = serializers.DictField(required=False, allow_null=True)
    country = serializers.DictField(required=False, allow_null=True)
    state = serializers.DictField(required=False, allow_null=True)
    is_active = serializers.BooleanField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)
    
    def to_representation(self, instance):
        """Convert model instance or dict to serializer representation"""
        if hasattr(instance, 'uuid'):
            # It's a model instance
            return {
                'uuid': str(instance.uuid),
                'company_name': instance.company_name,
                'address_line_1': instance.address_line_1,
                'address_line_2': instance.address_line_2,
                'group': {
                    'group_uuid': str(instance.group.uuid) if instance.group else None,
                    'group_name': instance.group.group_name if instance.group else None,
                } if instance.group else None,
                'country': {
                    'uuid': str(instance.country.uuid) if instance.country else None,
                    'name': instance.country.name if instance.country else None,
                } if instance.country else None,
                'state': {
                    'uuid': str(instance.state.uuid) if instance.state else None,
                    'name': instance.state.name if instance.state else None,
                } if instance.state else None,
                'is_active': instance.is_active,
                'created_at': instance.created_at.isoformat() if instance.created_at else None,
                'updated_at': instance.updated_at.isoformat() if instance.updated_at else None,
            }
        else:
            # It's already a dict, use parent implementation
            return super().to_representation(instance)


class CompanyUpdateResponseSerializer(serializers.Serializer):
    """Response serializer for company update endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = CompanyDataSerializer()


class CompanyListDataSerializer(serializers.Serializer):
    """Serializer for company list data with pagination"""
    companies = CompanyDataSerializer(many=True)
    pagination = PaginationDataSerializer()

