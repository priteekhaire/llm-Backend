from rest_framework import serializers


class PaginationDataSerializer(serializers.Serializer):
    """
    Reusable serializer for pagination metadata
    Use this serializer in list endpoints that support pagination
    """
    page = serializers.IntegerField()
    page_size = serializers.IntegerField()
    total_count = serializers.IntegerField()
    total_pages = serializers.IntegerField()
    has_next = serializers.BooleanField()
    has_previous = serializers.BooleanField()

