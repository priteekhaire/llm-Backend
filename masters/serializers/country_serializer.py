from rest_framework import serializers


class CountrySerializer(serializers.Serializer):
    """
    Request serializer for country endpoints
    """
    pass


class CountryDataSerializer(serializers.Serializer):
    """
    Serializer for country data
    """
    uuid = serializers.CharField()
    name = serializers.CharField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)


class CountriesListDataSerializer(serializers.Serializer):
    """
    Serializer for countries list data
    """
    countries = CountryDataSerializer(many=True)


class CountriesListResponseSerializer(serializers.Serializer):
    """
    Response serializer for countries list endpoint
    """
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = CountriesListDataSerializer()

