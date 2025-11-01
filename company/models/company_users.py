from django.db import models


class CompanyUser(models.Model):
    """
    CompanyUser model - Junction table linking users to companies with roles
    Has a unique composite constraint on (user, company)
    """
    id = models.AutoField(primary_key=True)
    company = models.ForeignKey('Company', on_delete=models.CASCADE, related_name='company_users', null=False, blank=False)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='company_users', null=False, blank=False)
    role = models.ForeignKey('users.Role', on_delete=models.SET_NULL, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'company_users'
        verbose_name = 'Company User'
        verbose_name_plural = 'Company Users'
        unique_together = [['user', 'company']]

    def __str__(self):
        return f"{self.user.username} - {self.company.company_name}"
