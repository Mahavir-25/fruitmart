from django.urls import path
from user.views import IndexView

urlpatterns = [
    path('dashboard/',IndexView.as_view(),name='dashboard')
]
