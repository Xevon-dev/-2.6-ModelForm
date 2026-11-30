from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def validate_single_line_product_title(value):
    if "\n" in value or "\r" in value:
        raise ValidationError(
            _("Поле %(field)s має містити один рядок."),
            params={"field": _("Назва товару")},
            code="single_line",
        )
