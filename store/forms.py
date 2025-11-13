from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Product, Order

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ("username", "email", "password1", "password2", "phone",)

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("category", "title", "description", "price", "stock", "featured")

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("full_name", "address", "city", "phone")
