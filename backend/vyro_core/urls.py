"""
URL configuration for vyro_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter
from accounts.views import CurrentUserView
from organizations.views import OrganizationViewSet, BranchViewSet, DepartmentViewSet, WorkplaceViewSet
from employees.views import EmployeeViewSet
from attendance.views import AttendanceEventViewSet

router = DefaultRouter()
router.register('organizations', OrganizationViewSet, basename='organization')
router.register('branches', BranchViewSet, basename='branch')
router.register('departments', DepartmentViewSet, basename='department')
router.register('workplaces', WorkplaceViewSet, basename='workplace')
router.register('employees', EmployeeViewSet, basename='employee')
router.register('attendance', AttendanceEventViewSet, basename='attendance')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('accounts.urls')),
    path('api/v1/users/me/', CurrentUserView.as_view(), name='current-user'),
    path('api/v1/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
