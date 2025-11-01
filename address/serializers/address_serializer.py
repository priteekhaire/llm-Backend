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

