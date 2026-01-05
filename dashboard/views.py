from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from accounts.models import Customer
from products.models import Product


class IndexView(LoginRequiredMixin,TemplateView):
    template_name ="dashboard/index.html"
    login_url="/"
    
class UserManagementView(LoginRequiredMixin,TemplateView):
    template_name="dashboard/user_management.html"
    login_url="/"    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        data=Customer.objects.all()
        context["customer_list"] =data 
        return context
    


class ProductManagementView(LoginRequiredMixin,TemplateView):
    template_name="dashboard/productmanagement.html"
    login_url='/'
    
    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        data=Product.objects.all()
        context["product_list"] =data
        return context
    
