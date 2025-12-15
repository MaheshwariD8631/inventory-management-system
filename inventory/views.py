
from django.shortcuts import render
from .models import Product, Supplier

def home(request):
    return render(request, 'home.html')

def products(request):
    data = Product.objects.all()
    return render(request, 'products.html', {'products': data})

def suppliers(request):
    data = Supplier.objects.all()
    return render(request, 'suppliers.html', {'suppliers': data})

# Create your views here.
