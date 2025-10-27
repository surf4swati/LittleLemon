from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth.models import User
from .models import MenuItem, TableBooking
from datetime import date, time

class MenuItemTests(APITestCase):
    def setUp(self):
        MenuItem.objects.create(name="Margherita Pizza", description="Classic", price="9.99")
        MenuItem.objects.create(name="Pasta", description="Creamy", price="11.50")

    def test_list_menu_items(self):
        url = reverse("menuitem-list")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertGreaterEqual(len(resp.json()), 2)

class BookingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="alice", password="password123")
        self.client = APIClient()
        # Login via JWT
        token_url = reverse("token_obtain_pair")
        resp = self.client.post(token_url, {"username": "alice", "password": "password123"}, format="json")
        self.assertEqual(resp.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {resp.data['access']}")

    def test_create_booking(self):
        url = reverse("booking-list")
        payload = {
            "name": "Alice",
            "email": "alice@example.com",
            "phone": "12345",
            "date": str(date.today()),
            "time": "19:00:00",
            "party_size": 4,
            "notes": "Window seat"
        }
        resp = self.client.post(url, payload, format="json")
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(TableBooking.objects.count(), 1)

class RegistrationTests(APITestCase):
    def test_register_user(self):
        url = reverse("register")
        resp = self.client.post(url, {"username": "bob", "password": "password123"}, format="json")
        self.assertEqual(resp.status_code, 201)
        # Login to confirm
        token_url = reverse("token_obtain_pair")
        resp2 = self.client.post(token_url, {"username": "bob", "password": "password123"}, format="json")
        self.assertEqual(resp2.status_code, 200)
        self.assertIn("access", resp2.data)
