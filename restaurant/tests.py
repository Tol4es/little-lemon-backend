from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import MenuItem


class MenuTests(TestCase):
    def setUp(self):
        MenuItem.objects.create(title="Pizza", price="10.00", inventory=5)
        self.client = APIClient()

    def test_menu_item(self):
        res = self.client.get("/api/menu/")
        self.assertEqual(res.status_code, status.HTTP_200_OK)


class BookingAuthTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_booking_requires_auth(self):
        payload = {
            "name": "John",
            "no_of_guests": 2,
            "booking_date": "2026-01-05",
        }
        res = self.client.post("/api/bookings/", payload, format="json")
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)