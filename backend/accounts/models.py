from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        PLATFORM_ADMIN = 'platform_admin', 'Platform Super Administrator'
        OWNER = 'owner', 'Organization Owner'
        ADMIN = 'admin', 'Organization Administrator'
        HR = 'hr', 'Human Resource Manager'
        BRANCH_MANAGER = 'branch_manager', 'Branch Manager'
        DEPARTMENT_MANAGER = 'department_manager', 'Department Manager'
        SUPERVISOR = 'supervisor', 'Supervisor'
        EMPLOYEE = 'employee', 'Employee'

    role = models.CharField(max_length=32, choices=Role.choices, default=Role.EMPLOYEE)
    organization = models.ForeignKey(
        'organizations.Organization',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='users',
    )
    phone = models.CharField(max_length=32, blank=True)

