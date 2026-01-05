from django.urls import path
from dashboard.views import IndexView,UserManagementView,ProductManagementView
urlpatterns = [
    path('',IndexView.as_view(),name='dashboard'),
    path('user/',UserManagementView.as_view(),name='usermanagement'),
    path('products/',ProductManagementView.as_view(),name='productmanagement')
    
    
]
