from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Customer


User = get_user_model()


class CustomerAPITests(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="AdminTest@123"
        )

        self.regular_user = User.objects.create_user(
            username="testuser",
            password="TestUser@123"
        )

        self.customer = Customer.objects.create(
            name="Rahul",
            email="rahul@example.com",
            city="Hyderabad"
        )

        self.customer_list_url = "/api/customers/"
        self.customer_detail_url = f"/api/customers/{self.customer.id}/"

    def authenticate(self, user):
        refresh = RefreshToken.for_user(user)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )

    def test_customer_creation_by_admin(self):
        self.authenticate(self.admin)

        response = self.client.post(
            self.customer_list_url,
            {
                "name": "Atul",
                "email": "atul@example.com",
                "city": "Hyderabad"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            Customer.objects.filter(email="atul@example.com").exists()
        )

    def test_duplicate_email_rejected(self):
        self.authenticate(self.admin)

        response = self.client.post(
            self.customer_list_url,
            {
                "name": "Duplicate",
                "email": "rahul@example.com",
                "city": "Hyderabad"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_customer_list_requires_authentication(self):
        response = self.client.get(self.customer_list_url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_regular_user_can_view_customers(self):
        self.authenticate(self.regular_user)

        response = self.client.get(self.customer_list_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_regular_user_cannot_create_customer(self):
        self.authenticate(self.regular_user)

        response = self.client.post(
            self.customer_list_url,
            {
                "name": "Forbidden",
                "email": "forbidden@example.com",
                "city": "Hyderabad"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_regular_user_cannot_update_customer(self):
        self.authenticate(self.regular_user)

        response = self.client.patch(
            self.customer_detail_url,
            {"city": "Bengaluru"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_regular_user_cannot_delete_customer(self):
        self.authenticate(self.regular_user)

        response = self.client.delete(self.customer_detail_url)

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_unknown_customer_returns_404(self):
        self.authenticate(self.admin)

        response = self.client.get("/api/customers/9999/")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)