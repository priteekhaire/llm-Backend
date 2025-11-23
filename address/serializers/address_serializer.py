from rest_framework import serializers


class AddressCreateSerializer(serializers.Serializer):
    """Request serializer for creating an address"""
    address_type = serializers.ChoiceField(choices=['person', 'client'], required=False, allow_null=True)
    address_title = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    forename = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    street_or_number = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    district = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)
    state_uuid = serializers.UUIDField(required=False, allow_null=True)
    status = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_1 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_2 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_3 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_4 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    telephone_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    telephone_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    fax_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    fax_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    mobile_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    mobile_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    is_active = serializers.BooleanField(required=False, default=True)


class AddressUpdateSerializer(serializers.Serializer):
    """Request serializer for updating an address"""
    address_type = serializers.ChoiceField(choices=['person', 'client'], required=False, allow_null=True)
    address_title = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    forename = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    street_or_number = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    district = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)
    state_uuid = serializers.UUIDField(required=False, allow_null=True)
    status = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_1 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_2 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_3 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    processing_indicator_4 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    telephone_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    telephone_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    fax_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    fax_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    mobile_prefix = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    mobile_number = serializers.CharField(max_length=50, required=False, allow_null=True, allow_blank=True)
    is_active = serializers.BooleanField(required=False)


class AddressDataSerializer(serializers.Serializer):
    """Serializer for address data in response"""
    uuid = serializers.CharField()
    address_type = serializers.CharField(required=False, allow_null=True)
    address_title = serializers.CharField(required=False, allow_null=True)
    name = serializers.CharField(required=False, allow_null=True)
    forename = serializers.CharField(required=False, allow_null=True)
    street_or_number = serializers.CharField(required=False, allow_null=True)
    district = serializers.CharField(required=False, allow_null=True)
    country = serializers.DictField(required=False, allow_null=True)
    state = serializers.DictField(required=False, allow_null=True)
    status = serializers.CharField(required=False, allow_null=True)
    processing_indicator_1 = serializers.CharField(required=False, allow_null=True)
    processing_indicator_2 = serializers.CharField(required=False, allow_null=True)
    processing_indicator_3 = serializers.CharField(required=False, allow_null=True)
    processing_indicator_4 = serializers.CharField(required=False, allow_null=True)
    telephone_prefix = serializers.CharField(required=False, allow_null=True)
    telephone_number = serializers.CharField(required=False, allow_null=True)
    fax_prefix = serializers.CharField(required=False, allow_null=True)
    fax_number = serializers.CharField(required=False, allow_null=True)
    mobile_prefix = serializers.CharField(required=False, allow_null=True)
    mobile_number = serializers.CharField(required=False, allow_null=True)
    is_active = serializers.BooleanField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)

    def to_representation(self, instance):
        """Convert model instance or dict to serializer representation"""
        if hasattr(instance, 'uuid'):
            # It's a model instance
            return {
                'uuid': str(instance.uuid),
                'address_type': instance.address_type,
                'address_title': instance.address_title,
                'name': instance.name,
                'forename': instance.forename,
                'street_or_number': instance.street_or_number,
                'district': instance.district,
                'country': {
                    'uuid': str(instance.country.uuid) if instance.country else None,
                    'name': instance.country.name if instance.country else None,
                } if instance.country else None,
                'state': {
                    'uuid': str(instance.state.uuid) if instance.state else None,
                    'name': instance.state.name if instance.state else None,
                } if instance.state else None,
                'status': instance.status,
                'processing_indicator_1': instance.processing_indicator_1,
                'processing_indicator_2': instance.processing_indicator_2,
                'processing_indicator_3': instance.processing_indicator_3,
                'processing_indicator_4': instance.processing_indicator_4,
                'telephone_prefix': instance.telephone_prefix,
                'telephone_number': instance.telephone_number,
                'fax_prefix': instance.fax_prefix,
                'fax_number': instance.fax_number,
                'mobile_prefix': instance.mobile_prefix,
                'mobile_number': instance.mobile_number,
                'is_active': instance.is_active,
                'created_at': instance.created_at.isoformat() if instance.created_at else None,
                'updated_at': instance.updated_at.isoformat() if instance.updated_at else None,
            }
        else:
            # It's already a dict, use parent implementation
            return super().to_representation(instance)


class AddressDetailResponseSerializer(serializers.Serializer):
    """Response serializer for address detail endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressDataSerializer()


class AddressListDataSerializer(serializers.Serializer):
    """Serializer for address list data"""
    addresses = AddressDataSerializer(many=True)


class AddressListResponseSerializer(serializers.Serializer):
    """Response serializer for address list endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressListDataSerializer()


class AddressCreateResponseSerializer(serializers.Serializer):
    """Response serializer for address create endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressDataSerializer()

