from rest_framework import serializers


class AddressBankCreateSerializer(serializers.Serializer):
    """Request serializer for creating an address bank"""
    bank_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    bin = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    bic = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)


class AddressBankUpdateSerializer(serializers.Serializer):
    """Request serializer for updating an address bank"""
    bank_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    bin = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    bic = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)


class AddressBankDataSerializer(serializers.Serializer):
    """Serializer for address bank data in response"""
    uuid = serializers.CharField()
    bank_name = serializers.CharField(required=False, allow_null=True)
    bin = serializers.CharField(required=False, allow_null=True)
    bic = serializers.CharField(required=False, allow_null=True)
    country = serializers.DictField(required=False, allow_null=True)
    address = serializers.DictField(required=False, allow_null=True)
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)


class AddressBankDetailResponseSerializer(serializers.Serializer):
    """Response serializer for address bank detail endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressBankDataSerializer()


class AddressBankListDataSerializer(serializers.Serializer):
    """Serializer for address bank list data"""
    address_banks = AddressBankDataSerializer(many=True)


class AddressBankListResponseSerializer(serializers.Serializer):
    """Response serializer for address bank list endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressBankListDataSerializer()


class AddressBankCreateResponseSerializer(serializers.Serializer):
    """Response serializer for address bank create endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = AddressBankDataSerializer()

