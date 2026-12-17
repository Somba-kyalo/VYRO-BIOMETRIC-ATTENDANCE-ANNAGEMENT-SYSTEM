import uuid
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from employees.models import Employee
from .models import AttendanceEvent
from .serializers import AttendanceEventSerializer


class AttendanceEventViewSet(viewsets.ModelViewSet):
    serializer_class = AttendanceEventSerializer
    permission_classes = [IsAuthenticated]
    queryset = AttendanceEvent.objects.select_related('organization', 'employee')

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.role == 'platform_admin':
            return queryset
        if self.request.user.organization_id:
            return queryset.filter(organization_id=self.request.user.organization_id)
        return queryset.none()

    def create(self, request, *args, **kwargs):
        event_id = request.data.get('event_id')
        if not event_id:
            return Response({'event_id': ['This field is required.']}, status=status.HTTP_400_BAD_REQUEST)
        try:
            uuid.UUID(str(event_id))
        except (ValueError, AttributeError, TypeError):
            return Response({'event_id': ['Must be a valid UUID.']}, status=status.HTTP_400_BAD_REQUEST)
        if event_id:
            existing = AttendanceEvent.objects.filter(event_id=event_id).first()
            if existing:
                return Response(AttendanceEventSerializer(existing).data, status=status.HTTP_200_OK)
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        event_id = uuid.UUID(str(self.request.data.get('event_id')))
        serializer.save(
            event_id=event_id,
            organization=self.request.user.organization,
            created_by=self.request.user,
            status='synced',
            synced_at=timezone.now(),
        )

    @action(detail=False, methods=['get'])
    def summary(self, request):
        if request.user.role == 'platform_admin':
            employees = Employee.objects.all()
            events = AttendanceEvent.objects.all()
        else:
            employees = Employee.objects.filter(organization=request.user.organization)
            events = AttendanceEvent.objects.filter(organization=request.user.organization)

        today = timezone.now().date()
        today_events = events.filter(occurred_at__date=today)
        clocked_in = today_events.filter(event_type='clock_in').values('employee_id').distinct().count()
        clocked_out = today_events.filter(event_type='clock_out').values('employee_id').distinct().count()
        active = employees.filter(employment_status='active').count()
        return Response({
            'total_employees': active,
            'clocked_in': clocked_in,
            'clocked_out': clocked_out,
            'absent': max(active - clocked_in, 0),
        })
