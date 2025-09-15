from django.shortcuts import render
from django.contrib.auth.models import User
from core.models import Product

def dashboard(request):
    users_count = User.objects.count()
    products_count = Product.objects.count()
    sales_count = 0        # later we’ll create a Sales model
    purchases_count = 0    # later we’ll create a Purchase model

    context = {
        'users_count': users_count,
        'products_count': products_count,
        'sales_count': sales_count,
        'purchases_count': purchases_count,
    }
    return render(request, 'dashboard.html', context)
