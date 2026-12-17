from django.conf import settings
from django.db import models


class Employee(models.Model):
    organization = models.ForeignKey(
        'organizations.Organization',
        on_delete=models.PROTECT,
        related_name='employees',
    )
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='employee_profile',
    )
    employee_number = models.CharField(max_length=50)
    department = models.ForeignKey(
        'organizations.Department',
        on_delete=models.PROTECT,
        related_name='employees',
    )
    workplace = models.ForeignKey(
        'organizations.Workplace',
        on_delete=models.PROTECT,
        related_name='employees',
    )
    supervisor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='supervised_employees',
    )
    job_title = models.CharField(max_length=160)
    employment_status = models.CharField(
        max_length=16,
        choices=[('active', 'Active'), ('suspended', 'Suspended'), ('inactive', 'Inactive')],
        default='active',
    )
    start_date = models.DateField()

    class Meta:
        unique_together = ('organization', 'employee_number')

