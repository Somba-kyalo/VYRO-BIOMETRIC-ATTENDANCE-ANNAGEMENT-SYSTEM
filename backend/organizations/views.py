from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Organization, Branch, Department, Workplace
from .serializers import OrganizationSerializer, BranchSerializer, DepartmentSerializer, WorkplaceSerializer


class TenantViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'platform_admin':
            return super().get_queryset()
        organization = self.request.user.organization
        if organization is None:
            return super().get_queryset().none()
        return super().get_queryset().filter(organization=organization)


class OrganizationViewSet(viewsets.ModelViewSet):
    serializer_class = OrganizationSerializer
    queryset = Organization.objects.all()
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'platform_admin':
            return Organization.objects.all()
        if self.request.user.organization_id:
            return Organization.objects.filter(id=self.request.user.organization_id)
        return Organization.objects.none()


class BranchViewSet(TenantViewSet):
    serializer_class = BranchSerializer
    queryset = Branch.objects.select_related('organization')


class DepartmentViewSet(TenantViewSet):
    serializer_class = DepartmentSerializer
    queryset = Department.objects.select_related('organization', 'branch')


class WorkplaceViewSet(TenantViewSet):
    serializer_class = WorkplaceSerializer
    queryset = Workplace.objects.select_related('organization', 'branch')
