class UserRole:
    """
    User role identifier constants
    Use these constants instead of hardcoded strings to avoid typos
    """
    ADMIN = "admin"
    SUPERADMIN = "superadmin"
    
    @classmethod
    def get_all_roles(cls):
        """Get all available role identifiers"""
        return [cls.ADMIN, cls.SUPERADMIN]

