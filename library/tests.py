from datetime import date
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from library.forms import ProductForm
from library.models import Product


class ProductModelTests(TestCase):
    def test_full_clean_rejects_non_positive_price(self):
        product = Product(
            title="Чай",
            price=Decimal("0.00"),
            quantity=1,
            received_date=date(2026, 1, 1),
        )

        with self.assertRaises(ValidationError) as raised:
            product.full_clean()

        self.assertIn("price", raised.exception.message_dict)

    def test_product_title_validator_rejects_newline(self):
        product = Product(
            title="Чай\nчорний",
            price=Decimal("10.00"),
            quantity=1,
            received_date=date(2026, 1, 1),
        )

        with self.assertRaises(ValidationError) as raised:
            product.full_clean()

        self.assertIn(
            "single_line",
            [error.code for error in raised.exception.error_dict["title"]],
        )

    def test_full_clean_rejects_negative_price_with_title_argument(self):
        product = Product(title="X", price=-5)

        with self.assertRaises(ValidationError) as raised:
            product.full_clean()

        self.assertIn("price", raised.exception.message_dict)


class ProductFormTests(TestCase):
    def test_title_is_normalized(self):
        form = ProductForm(
            data={
                "title": "  Кава  ",
                "description": "",
                "price": "125.50",
                "quantity": "4",
                "received_date": "2026-01-15",
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["title"], "Кава")


class ProductViewTests(TestCase):
    def product_data(self, **overrides):
        data = {
            "title": "Мед",
            "description": "Квітковий",
            "price": "80.00",
            "quantity": "3",
            "received_date": "2026-01-15",
        }
        data.update(overrides)
        return data

    def test_add_get_has_an_unbound_form(self):
        response = self.client.get(reverse("product-add"))

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context["form"].is_bound)

    def test_edit_get_uses_existing_product_instance(self):
        product = Product.objects.create(
            title="Мед",
            price=Decimal("80.00"),
            quantity=3,
            received_date=date(2026, 1, 15),
        )

        response = self.client.get(reverse("product-edit", args=[product.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["form"].instance, product)

    def test_create_product_uses_post_redirect_get(self):
        response = self.client.post(reverse("product-add"), self.product_data())

        self.assertRedirects(response, reverse("product-list"))
        self.assertTrue(Product.objects.filter(title="Мед").exists())

    def test_edit_product_updates_existing_instance(self):
        product = Product.objects.create(
            title="Мед",
            price=Decimal("80.00"),
            quantity=3,
            received_date=date(2026, 1, 15),
        )

        response = self.client.post(
            reverse("product-edit", args=[product.pk]),
            self.product_data(title="Гречка"),
        )

        self.assertRedirects(response, reverse("product-list"))
        product.refresh_from_db()
        self.assertEqual(product.title, "Гречка")

    def test_invalid_post_renders_bound_form_with_errors(self):
        response = self.client.post(
            reverse("product-add"),
            self.product_data(price="0"),
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].is_bound)
        self.assertIn("price", response.context["form"].errors)
