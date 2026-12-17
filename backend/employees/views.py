from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    queryset = Employee.objects.select_related(
        'organization', 'user', 'department', 'workplace', 'supervisor'
    )

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.role == 'platform_admin':
            return queryset
        if self.request.user.organization_id:
            return queryset.filter(organization_id=self.request.user.organization_id)
        return queryset.none()

    def perform_create(self, serializer):
        serializer.save(organization=self.request.user.organization)
