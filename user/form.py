from django import forms
from accounts.models import Customer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

class Add_UserForm(forms.form):
    name=forms.CharField(
        widget=forms.TextInput(attrs={
            "placeholder":"Username",
            "class":"form-control"
        })
    )
    
    firstname=forms.CharField(
        widget=forms.TextInput(attrs={
            "placeholder":"Firstname",
            "class":"form-control"
        })
    )
    lastname=forms.CharField(
        widget=forms.TextInput(attrs={
            "placeholder":"lastname",
            "class":"form-control"
        })
    )
    email=forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder":"Email",
            "class":"form-control"
        })
    )
    phone=forms.DecimalField(
        widget=forms.CharField(attrs={
            "placeholder":"phone",
            "class":"form-control"
        })
    )
    password=forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder":"password",
            "class":"form-control"
        })
    )
    
    