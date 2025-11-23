from rest_framework import serializers
from common.serializers import PaginationDataSerializer


class GroupBaseSerializer(serializers.Serializer):
    """Base serializer with common fields for Group Create and Update"""
    group_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    is_active = serializers.BooleanField(required=False)


class GroupCreateSerializer(GroupBaseSerializer):
    """Request serializer for creating a group"""
    group_name = serializers.CharField(max_length=255, required=True, error_messages={
        'required': 'Group name is required.',
        'blank': 'Group name cannot be blank.'
    })


class GroupUpdateSerializer(GroupBaseSerializer):
    """Request serializer for updating a group"""
    pass


class GroupDataSerializer(serializers.Serializer):
    """Serializer for group data in response"""
    uuid = serializers.CharField()
    group_name = serializers.CharField()
    is_active = serializers.BooleanField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)
    
    def to_representation(self, instance):
        """Convert model instance or dict to serializer representation"""
        if hasattr(instance, 'uuid'):
            # It's a model instance
            return {
                'uuid': str(instance.uuid),
                'group_name': instance.group_name,
                'is_active': instance.is_active,
                'created_at': instance.created_at.isoformat() if instance.created_at else None,
                'updated_at': instance.updated_at.isoformat() if instance.updated_at else None,
            }
        else:
            # It's already a dict, use parent implementation
            return super().to_representation(instance)


class GroupListDataSerializer(serializers.Serializer):
    """Serializer for group list data with pagination"""
    groups = GroupDataSerializer(many=True)
    pagination = PaginationDataSerializer()

