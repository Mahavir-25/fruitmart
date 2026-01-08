from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from products.models import Product
from django.shortcuts import redirect
from products.form import AddProductForm

class AddProductTemplateView(TemplateView):
    template_name = 'products/add_product.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = AddProductForm()
        return context

    def post(self, request, *args, **kwargs):
        form = AddProductForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')   # apna url name

        # agar error hai to same template me form ke sath
        return self.render_to_response({
            'form': form
        })