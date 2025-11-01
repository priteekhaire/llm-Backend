from asgiref.sync import sync_to_async
from company.models import CompanyUser


class CompanyUserRepository:
    """
    Repository for CompanyUser model with async operations
    """
    
    @staticmethod
    @sync_to_async
    def getById(id):
        """Get company user by ID"""
        try:
            return CompanyUser.objects.get(id=id)
        except CompanyUser.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getActiveCompanyUserByUser(user):
        """Get active company user for a user"""
        try:
            return CompanyUser.objects.filter(user=user, is_active=True).first()
        except CompanyUser.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def getActiveCompanyUserByUserWithRelations(user):
        """Get active company user for a user with related company, group and role"""
        try:
            return CompanyUser.objects.select_related('company', 'company__group', 'role').filter(user=user, is_active=True).first()
        except CompanyUser.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def create(**kwargs):
        """Create a new company user"""
        return CompanyUser.objects.create(**kwargs)
    
    @staticmethod
    @sync_to_async
    def update(id, **kwargs):
        """Update company user by ID"""
        try:
            company_user = CompanyUser.objects.get(id=id)
            for key, value in kwargs.items():
                setattr(company_user, key, value)
            company_user.save()
            return company_user
        except CompanyUser.DoesNotExist:
            return None
    
    @staticmethod
    @sync_to_async
    def delete(id):
        """Delete company user by ID"""
        try:
            company_user = CompanyUser.objects.get(id=id)
            company_user.delete()
            return True
        except CompanyUser.DoesNotExist:
            return False

