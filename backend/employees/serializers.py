from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = Employee
        fields = [
            'id', 'organization', 'user', 'employee_number', 'department',
            'workplace', 'supervisor', 'job_title', 'employment_status',
            'start_date', 'full_name', 'email',
        ]
