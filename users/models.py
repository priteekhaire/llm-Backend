# Import all models from the models folder
from .models.roles import Role
from .models.users import User

# Make models available at package level
__all__ = ['Role', 'User']
