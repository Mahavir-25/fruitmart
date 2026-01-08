from django import forms
from products.models import Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError


class AddProductForm(forms.ModelForm):
    
    class Meta:
        model=Product
        fields=['name','discription','price','images']
        name=forms.CharField(
            widget=forms.TextInput(attrs={
                'placeholder':'Product Name',
                'class': 'form-control'
            })
        )
        discription=forms.CharField(
            widget=forms.Textarea(attrs={
                'placeholder':'Product Discription',
                'class':'form-control'
            })
        )
        price=forms.IntegerField(
            widget=forms.NumberInput(attrs={
                'placeholder':'Price',
                'class':'form-control'
                
            })
        )
        images=forms.ImageField(
            widget=forms.FileInput(attrs={
                'placeholder':'Image',
                'class':'form-control'
            })
        )
    def clean(self):
        cleaned_data = super().clean()

        name = cleaned_data.get('name')
        description = cleaned_data.get('description')
        price = cleaned_data.get('price')
        image = cleaned_data.get('images')

        if not name:
            self.add_error('name', 'Product name is required')

        elif len(name) < 3:
            self.add_error('name', 'Product name must be at least 3 characters')

        if not description:
            self.add_error('description', 'Description is required')

        if price is None:
            self.add_error('price', 'Price is required')

        elif price <= 0:
            self.add_error('price', 'Price must be greater than 0')

        if image:
            if image.size > 2 * 1024 * 1024:
                self.add_error('images', 'Image size must be less than 2MB')

        return cleaned_data
        
        
        
    