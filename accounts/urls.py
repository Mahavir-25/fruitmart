from django.urls import path
from accounts.views import LoginView, SignupView, LogoutView,ForgotView

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('forgotpassword/', ForgotView.as_view(), name='forgot'),
    
]
