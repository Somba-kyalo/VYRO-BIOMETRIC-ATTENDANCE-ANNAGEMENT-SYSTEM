from django.db import models


class Organization(models.Model):
    name = models.CharField(max_length=180)
    registration_number = models.CharField(max_length=80, unique=True)
    status = models.CharField(
        max_length=16,
        choices=[('active', 'Active'), ('suspended', 'Suspended')],
        default='active',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Branch(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='branches')
    name = models.CharField(max_length=160)
    address = models.TextField(blank=True)

    def __str__(self):
        return f'{self.organization.name} - {self.name}'


class Department(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='departments')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='departments')
    name = models.CharField(max_length=160)

    class Meta:
        unique_together = ('organization', 'branch', 'name')


class Workplace(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='workplaces')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='workplaces')
    name = models.CharField(max_length=160)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    geofence_radius_m = models.PositiveIntegerField(default=100)

