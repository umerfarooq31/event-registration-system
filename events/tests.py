from django.contrib.auth.models import User

from rest_framework import status
from rest_framework.test import APITestCase

from .models import Event, Registration


class EventAPITestCase(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='user1',
            password='123456'
        )

        self.admin = User.objects.create_user(
            username='admin1',
            password='123456',
            is_staff=True
        )

        self.event = Event.objects.create(
            title='Django Workshop',
            description='Django REST Framework Workshop',
            location='Bahawalpur',
            start_date='2026-08-20',
            end_date='2026-08-21',
            capacity=2
        )

    def test_event_list(self):

        response = self.client.get(
            '/api/events/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_event_detail(self):

        response = self.client.get(
            f'/api/events/{self.event.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_normal_user_cannot_create_event(self):

        self.client.force_authenticate(
            user=self.user
        )

        data = {
            'title': 'New Event',
            'description': 'Test Event',
            'location': 'Bahawalpur',
            'start_date': '2026-09-01',
            'end_date': '2026-09-02',
            'capacity': 20
        }

        response = self.client.post(
            '/api/events/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_admin_can_create_event(self):

        self.client.force_authenticate(
            user=self.admin
        )

        data = {
            'title': 'Admin Event',
            'description': 'Created by admin',
            'location': 'Bahawalpur',
            'start_date': '2026-09-01',
            'end_date': '2026-09-02',
            'capacity': 20
        }

        response = self.client.post(
            '/api/events/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_user_can_register_for_event(self):

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            '/api/registrations/',
            {
                'event': self.event.id
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertTrue(
            Registration.objects.filter(
                user=self.user,
                event=self.event
            ).exists()
        )

    def test_user_cannot_register_twice(self):

        Registration.objects.create(
            user=self.user,
            event=self.event
        )

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.post(
            '/api/registrations/',
            {
                'event': self.event.id
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_event_capacity(self):

        user2 = User.objects.create_user(
            username='user2',
            password='123456'
        )

        user3 = User.objects.create_user(
            username='user3',
            password='123456'
        )

        Registration.objects.create(
            user=self.user,
            event=self.event
        )

        Registration.objects.create(
            user=user2,
            event=self.event
        )

        self.client.force_authenticate(
            user=user3
        )

        response = self.client.post(
            '/api/registrations/',
            {
                'event': self.event.id
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_user_only_sees_own_registrations(self):

        user2 = User.objects.create_user(
            username='user2',
            password='123456'
        )

        Registration.objects.create(
            user=self.user,
            event=self.event
        )

        Registration.objects.create(
            user=user2,
            event=self.event
        )

        self.client.force_authenticate(
            user=self.user
        )

        response = self.client.get(
            '/api/registrations/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_unauthenticated_user_cannot_register(self):

        response = self.client.post(
            '/api/registrations/',
            {
                'event': self.event.id
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )