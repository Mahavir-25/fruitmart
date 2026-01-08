from django.db import models
from django.conf import settings

class Product(models.Model):
    name=models.CharField(max_length=255)
    discription=models.TextField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class Product_image(models.Model):
    product_id=models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="images",  
        blank=True,
        null=True
    )
    product_image=models.ImageField(upload_to="product_images/",blank=True,null= True)
    image_name=models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
        