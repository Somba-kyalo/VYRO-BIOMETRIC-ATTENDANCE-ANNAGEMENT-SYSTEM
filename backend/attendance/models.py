import uuid
from django.conf import settings
from django.db import models


class AttendanceEvent(models.Model):
    class EventType(models.TextChoices):
        CLOCK_IN = 'clock_in', 'Clock in'
        CLOCK_OUT = 'clock_out', 'Clock out'

    class Source(models.TextChoices):
        MOBILE = 'mobile', 'Mobile'
        DEVICE = 'device', 'External device'
        MANUAL = 'manual', 'Manual'

    organization = models.ForeignKey(
        'organizations.Organization',
        on_delete=models.PROTECT,
        related_name='attendance_events',
    )
    employee = models.ForeignKey(
        'employees.Employee',
        on_delete=models.PROTECT,
        related_name='attendance_events',
    )
    event_type = models.CharField(max_length=16, choices=EventType.choices)
    event_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    device_id = models.CharField(max_length=128)
    source = models.CharField(max_length=16, choices=Source.choices, default=Source.MOBILE)
    occurred_at = models.DateTimeField()
    received_at = models.DateTimeField(auto_now_add=True)
    synced_at = models.DateTimeField(null=True, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    status = models.CharField(
        max_length=16,
        choices=[('received', 'Received'), ('synced', 'Synced'), ('rejected', 'Rejected'), ('review', 'Requires review')],
        default='received',
    )
    rejection_reason = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='attendance_events_created',
    )

    class Meta:
        ordering = ['-occurred_at']
        indexes = [
            models.Index(fields=['organization', 'employee', 'occurred_at']),
            models.Index(fields=['event_id']),
        ]
