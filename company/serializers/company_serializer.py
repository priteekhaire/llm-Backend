from rest_framework import serializers


class CompanyUpdateSerializer(serializers.Serializer):
    """Request serializer for updating a company"""
    company_name = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    address_line_1 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    address_line_2 = serializers.CharField(max_length=255, required=False, allow_null=True, allow_blank=True)
    country_uuid = serializers.UUIDField(required=False, allow_null=True)
    state_uuid = serializers.UUIDField(required=False, allow_null=True)
    is_active = serializers.BooleanField(required=False)


class CompanyDataSerializer(serializers.Serializer):
    """Serializer for company data in response"""
    uuid = serializers.CharField()
    company_name = serializers.CharField()
    address_line_1 = serializers.CharField(required=False, allow_null=True)
    address_line_2 = serializers.CharField(required=False, allow_null=True)
    country = serializers.DictField(required=False, allow_null=True)
    state = serializers.DictField(required=False, allow_null=True)
    is_active = serializers.BooleanField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)


class CompanyUpdateResponseSerializer(serializers.Serializer):
    """Response serializer for company update endpoint"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = CompanyDataSerializer()

