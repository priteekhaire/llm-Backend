from rest_framework import serializers
from common.serializers import PaginationDataSerializer


class RoleDataSerializer(serializers.Serializer):
    """Serializer for role data in response"""
    uuid = serializers.CharField()
    name = serializers.CharField()
    identifier = serializers.CharField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)
    
    def to_representation(self, instance):
        """Convert model instance or dict to serializer representation"""
        if hasattr(instance, 'uuid'):
            # It's a model instance
            return {
                'uuid': str(instance.uuid),
                'name': instance.name,
                'identifier': instance.identifier,
                'created_at': instance.created_at.isoformat() if instance.created_at else None,
                'updated_at': instance.updated_at.isoformat() if instance.updated_at else None,
            }
        else:
            # It's already a dict, use parent implementation
            return super().to_representation(instance)


class RoleListDataSerializer(serializers.Serializer):
    """Serializer for role list data with pagination"""
    roles = RoleDataSerializer(many=True)
    pagination = PaginationDataSerializer()

