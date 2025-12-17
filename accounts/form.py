from django import forms
from accounts.models import Customer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

User = get_user_model()


class SignupForm(forms.ModelForm):
   
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'class': 'form-control'
        })
    )
    
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm Password',
            'class': 'form-control'
        })
    )

    class Meta:
        model = Customer
        fields = ['username', 'email', 'password','phone_number']

        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Username',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'form-control'
            }),
            'phone_number' : forms.TextInput(attrs={
                'placeholder': 'Enter phone number',
                'class': 'form-control'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise ValidationError("Passwords do not match!")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

    

class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter email",
            "class": "form-control"
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter Password",
            "class": "form-control"
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        identifier = cleaned_data.get('email')  # this field becomes username or email
        password = cleaned_data.get('password')

        if identifier and password:

            # First try: Check if identifier is an email
            if "@" in identifier:
                user_obj = Customer.objects.filter(email=identifier).first()
            else:
                # Otherwise treat as username
                user_obj = Customer.objects.filter(username=identifier).first()

            if user_obj is None:
                raise forms.ValidationError("Invalid email/username or password")

            # Authenticate
            user = authenticate(username=user_obj.username, password=password)

            if user is None:
                raise forms.ValidationError("Invalid email/username or password")

            cleaned_data["user"] = user

        return cleaned_data
class ForgotForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter email",
            "class": "form-control",
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "New Password",
            "class": "form-control",
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm Password",
            "class": "form-control",
        })
    )

    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get("email")
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        # 1️⃣ Email validation
        if not email:
            self.add_error("email", "Email is required")
            return cleaned_data

        user_obj = Customer.objects.filter(email=email).first()
        if not user_obj:
            self.add_error("email", "No account found with this email")
            return cleaned_data

        # 2️⃣ Password validation
        if not password or not confirm_password:
            raise forms.ValidationError("Both password fields are required")

        if password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match")
            return cleaned_data

        # 3️⃣ Save user for view
        cleaned_data["user"] = user_obj
        cleaned_data["new_password"] = password

        return cleaned_data


