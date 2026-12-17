import uuid
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient
from accounts.models import User
from organizations.models import Organization, Branch, Department, Workplace
from employees.models import Employee


class AttendanceApiTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(
            name='VYRO Test',
            registration_number='VYRO-001',
        )
        self.user = User.objects.create_user(
            username='admin',
            password='test-password',
            role=User.Role.ADMIN,
            organization=self.organization,
        )
        branch = Branch.objects.create(organization=self.organization, name='HQ')
        department = Department.objects.create(
            organization=self.organization,
            branch=branch,
            name='Operations',
        )
        workplace = Workplace.objects.create(
            organization=self.organization,
            branch=branch,
            name='Main Site',
        )
        self.employee = Employee.objects.create(
            organization=self.organization,
            user=self.user,
            employee_number='EMP-001',
            department=department,
            workplace=workplace,
            job_title='Supervisor',
            start_date='2026-01-01',
        )
        self.client = APIClient()
        response = self.client.post('/api/v1/auth/token/', {
            'username': 'admin',
            'password': 'test-password',
        })
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.json()['access']}")

    def test_duplicate_event_id_is_idempotent(self):
        event_id = str(uuid.uuid4())
        payload = {
            'organization': self.organization.id,
            'employee': self.employee.id,
            'event_type': 'clock_in',
            'event_id': event_id,
            'device_id': 'device-001',
            'source': 'mobile',
            'occurred_at': timezone.now().isoformat(),
        }
        first = self.client.post('/api/v1/attendance/', payload)
        second = self.client.post('/api/v1/attendance/', payload)
        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 200)
        self.assertEqual(first.json()['event_id'], second.json()['event_id'])
