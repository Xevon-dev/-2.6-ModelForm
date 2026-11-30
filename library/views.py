from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import ListView

from library.forms import ProductForm
from library.models import Product


class ProductListView(ListView):
    model = Product
    template_name = "library/product_list.html"
    context_object_name = "products"


class ProductCreateUpdateView(View):
    template_name = "library/product_form.html"

    def get_product(self):
        product_id = self.kwargs.get("pk")
        if product_id is None:
            return None
        return get_object_or_404(Product, pk=product_id)

    def render_form(self, request, form, product):
        return render(
            request,
            self.template_name,
            {
                "form": form,
                "product": product,
                "page_title": "Редагувати товар" if product else "Додати товар",
            },
        )

    def get(self, request, *args, **kwargs):
        product = self.get_product()
        return self.render_form(request, ProductForm(instance=product), product)

    def post(self, request, *args, **kwargs):
        product = self.get_product()
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            saved_product = form.save()
            message = (
                "Зміни товару збережено."
                if product
                else f"Товар «{saved_product.title}» додано."
            )
            messages.success(request, message)
            return redirect("product-list")
        return self.render_form(request, form, product)
