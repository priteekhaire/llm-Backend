from rest_framework import serializers


class StateSerializer(serializers.Serializer):
    """
    Request serializer for state endpoints
    """
    pass


class StateDataSerializer(serializers.Serializer):
    """
    Serializer for state data
    """
    uuid = serializers.CharField()
    name = serializers.CharField()
    country = serializers.DictField()
    created_at = serializers.CharField(required=False, allow_null=True)
    updated_at = serializers.CharField(required=False, allow_null=True)


class StatesListDataSerializer(serializers.Serializer):
    """
    Serializer for states list data
    """
    states = StateDataSerializer(many=True)


class StatesListResponseSerializer(serializers.Serializer):
    """
    Response serializer for states list endpoint
    """
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = StatesListDataSerializer()

