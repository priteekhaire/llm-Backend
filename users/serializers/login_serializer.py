from rest_framework import serializers


class LoginSerializer(serializers.Serializer):
    """
    Serializer for user login
    """
    email = serializers.EmailField(required=True, error_messages={
        'required': 'Email is required.',
        'blank': 'Email cannot be blank.',
        'invalid': 'Please provide a valid email address.'
    })
    password = serializers.CharField(required=True, write_only=True, error_messages={
        'required': 'Password is required.',
        'blank': 'Password cannot be blank.'
    })

