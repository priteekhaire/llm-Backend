from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class UserRegistrationSerializer(serializers.Serializer):
    """
    Serializer for user registration with group and company creation
    """
    group_name = serializers.CharField(required=True, max_length=255, error_messages={
        'required': 'Group name is required.',
        'blank': 'Group name cannot be blank.'
    })
    company_name = serializers.CharField(required=True, max_length=255, error_messages={
        'required': 'Company name is required.',
        'blank': 'Company name cannot be blank.'
    })
    first_name = serializers.CharField(required=True, max_length=255, error_messages={
        'required': 'First name is required.',
        'blank': 'First name cannot be blank.'
    })
    last_name = serializers.CharField(max_length=255, required=False, allow_blank=True)
    email = serializers.EmailField(required=True, error_messages={
        'required': 'Email is required.',
        'blank': 'Email cannot be blank.',
        'invalid': 'Please provide a valid email address.'
    })
    password = serializers.CharField(required=True, write_only=True, error_messages={
        'required': 'Password is required.',
        'blank': 'Password cannot be blank.'
    })

    def validate_email(self, value):
        """
        Validate that email doesn't already exist in the database
        """
        # Note: Email existence validation happens in the view to support async operations
        return value
    
    def validate_password(self, value):
        """
        Validate password strength
        """
        try:
            validate_password(value)
        except ValidationError as e:
            raise serializers.ValidationError(list(e.messages))
        return value

