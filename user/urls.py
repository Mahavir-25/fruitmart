from django.urls import path
from user.views import IndexView,UserManagementView

urlpatterns = [
    path('',IndexView.as_view(),name='dashboard'),
    path('user/',UserManagementView.as_view(),name='usermanagement')
]
