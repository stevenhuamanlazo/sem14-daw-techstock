from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product


class ProductApiTests(APITestCase):
    def setUp(self):
        self.client.force_authenticate(User.objects.create_user("tester"))
        self.category = Category.objects.create(name="Laptops")
        self.product = Product.objects.create(
            sku="LAP-001", name="Laptop", price="2500.00",
            stock=3, category=self.category)

    def move(self, kind, quantity):
        data = {"product": self.product.id, "movement_type": kind,
                "quantity": quantity}
        return self.client.post("/api/movements/", data)

    def test_list_products(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.data["count"], 1)

    def test_rejects_invalid_price(self):
        data = {"sku": "LAP-002", "name": "Otra", "price": "0",
                "stock": 1, "category": self.category.id}
        response = self.client.post("/api/products/", data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_low_stock(self):
        response = self.client.get("/api/products/low-stock/")
        self.assertEqual(response.data["count"], 1)

    def test_movement_updates_stock(self):
        self.assertEqual(self.move("IN", 5).status_code, status.HTTP_201_CREATED)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 8)

    def test_rejects_insufficient_stock(self):
        self.assertEqual(self.move("OUT", 50).status_code,
                         status.HTTP_400_BAD_REQUEST)

    def test_summary(self):
        response = self.client.get("/api/products/summary/")
        self.assertEqual(response.data["inventory_value"], "7500.00")

    def test_anonymous_cannot_register_movement(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.move("IN", 1).status_code, status.HTTP_403_FORBIDDEN)

    def test_anonymous_can_read(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.client.get("/api/products/").status_code, 200)

    def test_export_csv(self):
        response = self.client.get("/api/products/export/")
        self.assertIn("LAP-001", response.content.decode("utf-8-sig"))
