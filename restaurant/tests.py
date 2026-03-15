from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from rest_framework import status
from .models import MenuItem, Booking
from django.utils import timezone


class MenuItemTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        self.menu_item = MenuItem.objects.create(
            title='Greek Salad',
            price=12.99,
            inventory=50
        )

    def test_get_all_menu_items(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_single_menu_item(self):
        response = self.client.get(f'/api/menu/{self.menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Greek Salad')

    def test_create_menu_item(self):
        data = {'title': 'Bruschetta', 'price': 8.99, 'inventory': 30}
        response = self.client.post('/api/menu/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_menu_item(self):
        data = {'title': 'Greek Salad Updated', 'price': 14.99, 'inventory': 45}
        response = self.client.put(f'/api/menu/{self.menu_item.id}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_menu_item(self):
        response = self.client.delete(f'/api/menu/{self.menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_access(self):
        self.client.credentials()
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingTest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser2', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        self.booking = Booking.objects.create(
            name='John Doe',
            no_of_guests=4,
            booking_date=timezone.now()
        )

    def test_get_all_bookings(self):
        response = self.client.get('/api/tables/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_single_booking(self):
        response = self.client.get(f'/api/tables/{self.booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'John Doe')

    def test_create_booking(self):
        data = {
            'name': 'Jane Smith',
            'no_of_guests': 2,
            'booking_date': '2024-12-25T19:00:00Z'
        }
        response = self.client.post('/api/tables/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_update_booking(self):
        data = {
            'name': 'John Doe Updated',
            'no_of_guests': 6,
            'booking_date': '2024-12-25T20:00:00Z'
        }
        response = self.client.put(f'/api/tables/{self.booking.id}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_booking(self):
        response = self.client.delete(f'/api/tables/{self.booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class UserAuthTest(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_register_user(self):
        data = {
            'username': 'newuser',
            'password': 'newpass123',
            'email': 'newuser@test.com'
        }
        response = self.client.post('/auth/users/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_login_get_token(self):
        User.objects.create_user(username='loginuser', password='loginpass123')
        data = {'username': 'loginuser', 'password': 'loginpass123'}
        response = self.client.post('/auth/token/login/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('auth_token', response.data)