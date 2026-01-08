from django.urls import path
from products.views import AddProductTemplateView

urlpatterns = [
    path('addproduct',AddProductTemplateView.as_view(),name='addproduct')
    
]