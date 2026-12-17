from rest_framework import serializers
from .models import AttendanceEvent


class AttendanceEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceEvent
        fields = [
            'id', 'organization', 'employee', 'event_type', 'event_id',
            'device_id', 'source', 'occurred_at', 'received_at', 'synced_at',
            'latitude', 'longitude', 'status', 'rejection_reason',
        ]
        read_only_fields = ['id', 'received_at', 'synced_at', 'status', 'rejection_reason']
