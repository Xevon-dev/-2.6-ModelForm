from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from library.validators import validate_single_line_product_title


class Product(models.Model):
    title = models.CharField(
        "Назва товару",
        max_length=120,
        validators=[validate_single_line_product_title],
    )
    description = models.TextField("Опис", blank=True)
    price = models.DecimalField(
        "Ціна",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    quantity = models.PositiveIntegerField("Кількість", default=0)
    received_date = models.DateField("Дата надходження", default=timezone.localdate)

    class Meta:
        ordering = ["title"]
        verbose_name = "товар"
        verbose_name_plural = "товари"

    def clean(self):
        super().clean()
        if self.price is not None and self.price <= 0:
            raise ValidationError({"price": _("Ціна має бути більшою за нуль.")})

    def __str__(self):
        return self.title
