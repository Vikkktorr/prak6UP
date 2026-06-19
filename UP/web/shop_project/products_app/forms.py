from django import forms
from .models import Product, Category, Brand, Supplier, Order
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'in_stock', 'photo', 'category', 'brand', 'fish_types', 'suppliers']


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description']


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['name', 'country', 'description', 'photo']


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'phone', 'email', 'address']


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['user', 'status']

class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        label='Логин пользователя',
        widget=forms.TextInput(attrs={'class': 'form-control',}),
        min_length=2
    )
    email = forms.CharField(
        label='Электронная почта',
        widget=forms.EmailInput(attrs={'class':'form-control',}),
    )
    password1 = forms.CharField(
        label="Придумайте пароль",
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )
    password2 = forms.CharField(
        label="Придумайте пароль",
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин пользователя',
        widget=forms.TextInput(attrs={'class': 'form-control',}),
        min_length=2
    )
    password = forms.CharField(
        label="Придумайте пароль",
        widget=forms.PasswordInput(attrs={'class':'form-control',}),
    )

