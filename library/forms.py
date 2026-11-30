from django import forms

from library.models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("title", "description", "price", "quantity", "received_date")
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Наприклад, Кава"}
            ),
            "description": forms.Textarea(
                attrs={"class": "form-control", "rows": 4}
            ),
            "price": forms.NumberInput(
                attrs={"class": "form-control", "min": "0.01", "step": "0.01"}
            ),
            "quantity": forms.NumberInput(
                attrs={"class": "form-control", "min": "0", "step": "1"}
            ),
            "received_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"class": "form-control", "type": "date"},
            ),
        }
        labels = {
            "title": "Назва товару",
            "description": "Опис",
            "price": "Ціна, грн",
            "quantity": "Кількість на складі",
            "received_date": "Дата надходження",
        }
        help_texts = {
            "title": "Вкажіть коротку назву товару.",
            "description": "Необов’язковий опис або примітка.",
            "price": "Ціна має бути більшою за нуль.",
            "quantity": "Введіть ціле невід’ємне число.",
            "received_date": "Оберіть дату надходження товару.",
        }

    def clean_title(self):
        return self.cleaned_data["title"].strip()
