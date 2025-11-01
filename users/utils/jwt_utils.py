import jwt
import datetime
from asgiref.sync import sync_to_async
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


class JWTUtils:
    """
    Utility class for JWT token generation and validation
    """
    
    @staticmethod
    def generate_access_token(user):
        """
        Generate JWT access token for a user
        
        Args:
            user: User instance
            
        Returns:
            str: JWT access token
        """
        payload = {
            'user_id': user.id,
            'email': user.email,
            'username': user.username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24),
            'iat': datetime.datetime.utcnow(),
            'type': 'access'
        }
        
        token = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm='HS256'
        )
        
        return token
    
    @staticmethod
    def decode_access_token(token):
        """
        Decode and validate JWT access token
        
        Args:
            token: JWT access token string
            
        Returns:
            dict: Decoded token payload
            
        Raises:
            jwt.ExpiredSignatureError: If token is expired
            jwt.InvalidTokenError: If token is invalid
        """
        try:
            payload = jwt.decode(
                token,
                settings.SECRET_KEY,
                algorithms=['HS256']
            )
            
            # Verify token type
            if payload.get('type') != 'access':
                raise jwt.InvalidTokenError("Invalid token type")
            
            return payload
        except jwt.ExpiredSignatureError:
            raise jwt.ExpiredSignatureError("Token has expired")
        except jwt.InvalidTokenError as e:
            raise jwt.InvalidTokenError(f"Invalid token: {str(e)}")
    
    @staticmethod
    def get_user_from_token(token):
        """
        Get user instance from JWT token
        
        Args:
            token: JWT access token string
            
        Returns:
            User: User instance
            
        Raises:
            User.DoesNotExist: If user doesn't exist
            jwt.InvalidTokenError: If token is invalid
        """
        payload = JWTUtils.decode_access_token(token)
        user_id = payload.get('user_id')
        
        try:
            user = User.objects.get(id=user_id)
            return user
        except User.DoesNotExist:
            raise jwt.InvalidTokenError("User not found")
    
    @staticmethod
    @sync_to_async
    def get_user_from_token_async(token):
        """
        Get user instance from JWT token (async version)
        
        Args:
            token: JWT access token string
            
        Returns:
            User: User instance or None
            
        Raises:
            jwt.InvalidTokenError: If token is invalid
        """
        payload = JWTUtils.decode_access_token(token)
        user_id = payload.get('user_id')
        
        try:
            user = User.objects.get(id=user_id)
            return user
        except User.DoesNotExist:
            raise jwt.InvalidTokenError("User not found")

