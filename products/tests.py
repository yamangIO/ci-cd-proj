from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from .models import Product


class ProductTestCase(TestCase):

    def test_product_creation(self):

        product = Product.objects.create(
            name="Laptop",
            price=1500000
        )

        self.assertEqual(product.name, "Laptop")

        self.assertEqual(product.price, 1500000)

    def test_product_name(self):

        product = Product.objects.create(
            name="Phone",
            price=500000
        )

        self.assertEqual(str(product), "Desktop")