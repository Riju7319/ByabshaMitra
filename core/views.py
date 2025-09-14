from django.shortcuts import render
from django.db import models   
from .models import Product

# Create your views here.
def dashboard(request):
    products = Product.objects.all()
    low_stock_products = products.filter(quantity__lte=models.F('reorder_level'))
    
    context = {
        'products': products,
        'low_stock_products': low_stock_products,
    }
    return render(request, 'core/dashboard.html', context)